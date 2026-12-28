# Makes inst/tutorials/optimization/data/faithful.csv.
# Run from the package root: Rscript data-raw/make_optimization_data.R
write.csv(datasets::faithful, "inst/tutorials/optimization/data/faithful.csv", row.names = FALSE, quote = FALSE)
