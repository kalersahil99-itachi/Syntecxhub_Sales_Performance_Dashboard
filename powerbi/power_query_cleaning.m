// Power Query (M) cleaning script for eazydiner_sales_raw.csv
// Power BI: Home > Transform data > New Source > Blank Query > Advanced Editor, paste this, update the file path.
let
Source = Csv.Document(File.Contents("C:\path\to\eazydiner_sales_raw.csv"), [Delimiter = ",", Columns = 15, QuoteStyle = QuoteStyle.None]),
#"Promoted headers" = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
#"Blanks to null" = Table.ReplaceValue(#"Promoted headers", "", null, Replacer.ReplaceValue, Table.ColumnNames(#"Promoted headers")),
#"Changed column type" = Table.TransformColumnTypes(#"Blanks to null", {{"Booking_ID", type text}, {"Booking_Date", type date}, {"Customer_ID", type text}, {"Membership", type text}, {"Platform", type text}, {"Region", type text}, {"City", type text}, {"Cuisine", type text}, {"Restaurant", type text}, {"Deal_Type", type text}, {"Covers", Int64.Type}, {"Bill_Amount", type number}, {"Discount", type number}, {"Sales", type number}, {"Profit", type number}}),
#"Removed duplicates" = Table.Distinct(#"Changed column type", {"Booking_ID"}),
#"Cleaned text" = Table.TransformColumns(#"Removed duplicates", {{"Region", Text.Trim, type text}, {"City", each Text.Proper(Text.Trim(_)), type text}, {"Cuisine", Text.Trim, type text}, {"Restaurant", Text.Trim, type text}}),
CuisineMap = Table.Distinct(Table.SelectRows(#"Cleaned text", each [Cuisine] <> null and [Cuisine] <> ""), {"Restaurant"}),
CuisineRec = Record.FromList(CuisineMap[Cuisine], CuisineMap[Restaurant]),
RegionMap = Table.Distinct(Table.SelectRows(#"Cleaned text", each [Region] <> null and [Region] <> ""), {"City"}),
RegionRec = Record.FromList(RegionMap[Region], RegionMap[City]),
#"Filled cuisine" = Table.ReplaceValue(#"Cleaned text", each [Cuisine], each if [Cuisine] = null or [Cuisine] = "" then Record.FieldOrDefault(CuisineRec, [Restaurant], null) else [Cuisine], Replacer.ReplaceValue, {"Cuisine"}),
#"Filled region" = Table.ReplaceValue(#"Filled cuisine", each [Region], each if [Region] = null or [Region] = "" then Record.FieldOrDefault(RegionRec, [City], null) else [Region], Replacer.ReplaceValue, {"Region"}),
#"Recalculated sales" = Table.ReplaceValue(#"Filled region", each [Sales], each if [Sales] = null then Number.Round([Bill_Amount] * (1 - [Discount]), 2) else [Sales], Replacer.ReplaceValue, {"Sales"}),
#"Removed nulls" = Table.SelectRows(#"Recalculated sales", each [Booking_Date] <> null and [Covers] <> null and [Customer_ID] <> null and [Profit] <> null and [Sales] <> null),
#"Added year" = Table.AddColumn(#"Removed nulls", "Year", each Date.Year([Booking_Date]), Int64.Type),
#"Added quarter" = Table.AddColumn(#"Added year", "Quarter", each "Q" & Text.From(Date.QuarterOfYear([Booking_Date])), type text),
#"Added month" = Table.AddColumn(#"Added quarter", "Month", each Date.StartOfMonth([Booking_Date]), type date),
#"Fixed types" = Table.TransformColumnTypes(#"Added month", {{"Region", type text}, {"Cuisine", type text}, {"Sales", type number}})
in
#"Fixed types"
