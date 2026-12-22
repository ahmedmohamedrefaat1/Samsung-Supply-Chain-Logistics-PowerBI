/* ============================================================================
   Samsung Supply Chain & Logistics — Parameterized Power Query (M) Scripts
   Author: Ahmed Mohamed Refaat (https://github.com/ahmedmohamedrefaat1)
   Purpose: Portable data-ingestion queries replacing local hardcoded file paths.
            Create a Power Query Text parameter named `DataFolderPath` pointing
            to your local `data` directory (e.g. "C:\Projects\Samsung-BI\data").
   ============================================================================ */

// 1. Parameter Definition (create as a Power Query Parameter: DataFolderPath)
// "C:\path\to\Samsung-Supply-Chain-Logistics-PowerBI\data" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]

// 2. Helper Function: fnLoadCsv
let
    fnLoadCsv = (FileName as text) as table =>
        let
            FullPath = Text.TrimEnd(DataFolderPath, "\") & "\" & FileName,
            Source = Csv.Document(
                File.Contents(FullPath),
                [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]
            ),
            PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true])
        in
            PromotedHeaders
in
    fnLoadCsv

// 3. dim_product (Adds `product_sku_label` to disambiguate duplicate "Galaxy S24 Ultra" names)
let
    Source = fnLoadCsv("dim_product.csv"),
    ChangedTypes = Table.TransformColumnTypes(Source, {
        {"product_id", Int64.Type},
        {"product_key", type text},
        {"product_name", type text},
        {"category", type text},
        {"product_line", type text},
        {"spec", type text},
        {"color", type text},
        {"unit_price", type number},
        {"unit_cost", type number},
        {"weight_kg", type number},
        {"Img", type text}
    }),
    AddedSkuLabel = Table.AddColumn(
        ChangedTypes,
        "product_sku_label",
        each [product_name] & " (" & [spec] & ")",
        type text
    )
in
    AddedSkuLabel

// 4. dim_date (Adds `Month_Short` and numeric sort column `month` for chronological charts)
let
    Source = fnLoadCsv("dim_date.csv"),
    ChangedTypes = Table.TransformColumnTypes(Source, {
        {"date_key", Int64.Type},
        {"date", type date},
        {"year", Int64.Type},
        {"quarter", Int64.Type},
        {"month", Int64.Type},
        {"month_name", type text},
        {"week", Int64.Type},
        {"day", Int64.Type},
        {"day_of_week", Int64.Type},
        {"day_name", type text},
        {"is_weekend", type logical}
    }),
    AddedMonthShort = Table.AddColumn(
        ChangedTypes,
        "Month_Short",
        each Text.Start([month_name], 3),
        type text
    )
in
    AddedMonthShort

// 5. fact_shipment (Adds data-quality flag for orphan dimension keys)
let
    Source = fnLoadCsv("fact_shipment.csv"),
    ChangedTypes = Table.TransformColumnTypes(Source, {
        {"shipment_id", Int64.Type},
        {"ship_date_key", Int64.Type},
        {"delivery_date_key", Int64.Type},
        {"product_id", Int64.Type},
        {"facility_id", Int64.Type},
        {"customer_id", Int64.Type},
        {"quantity", Int64.Type},
        {"carrier", type text},
        {"status", type text},
        {"shipping_cost", type number},
        {"total_weight_kg", type number},
        {"tracking_number", type text},
        {"delay_reason", type text}
    }),
    CleanedDelayReason = Table.TransformColumns(ChangedTypes, {
        {"delay_reason", each if _ = null or Text.Trim(_) = "" then "None" else Text.Trim(_), type text}
    })
in
    CleanedDelayReason
