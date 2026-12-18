# Extract the IEA-based electricity output by country, fuel and year from the
# GCAM-core energy balance stored in gcamdata's PREBUILT_DATA.rda
# (L101.en_bal_EJ_ctry_Si_Fi_Yh_full). GCAM-Europe uses this balance where
# Eurostat has no data (for example, the UK in 2020-2021 or Switzerland).
#
# Usage: Rscript extract_iea_electricity.R <PREBUILT_DATA.rda> <output.csv> [year]

args <- commandArgs(trailingOnly = TRUE)
if (length(args) < 2) stop("Usage: Rscript extract_iea_electricity.R <PREBUILT_DATA.rda> <output.csv> [year]")
year <- if (length(args) >= 3) as.integer(args[3]) else 2021L

load(args[1])
bal <- PREBUILT_DATA[["L101.en_bal_EJ_ctry_Si_Fi_Yh_full"]]
if (is.null(bal)) stop("L101.en_bal_EJ_ctry_Si_Fi_Yh_full not found in PREBUILT_DATA")

out <- bal[bal$year == year &
             bal$sector %in% c("out_electricity generation", "out_chp_elec"), ]
out <- aggregate(value ~ iso + fuel, data = out, FUN = sum)
names(out)[names(out) == "value"] <- "value_EJ"
write.csv(out, args[2], row.names = FALSE)
cat("Wrote", nrow(out), "rows to", args[2], "\n")
