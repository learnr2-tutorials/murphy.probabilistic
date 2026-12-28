# Makes the data files of the probability-multivariate tutorial.
# Run from the package root: Rscript data-raw/make_probability_multivariate_data.R
out <- "inst/tutorials/probability-multivariate/data"
dir.create(out, showWarnings = FALSE, recursive = TRUE)

# Palmer penguins (Gorman, Williams and Fraser 2014), CC0, from the
# palmerpenguins R package: all 344 rows, missing values left empty.
write.csv(palmerpenguins::penguins, file.path(out, "penguins.csv"),
          row.names = FALSE, na = "", quote = FALSE)

# Old Faithful eruptions, R's datasets::faithful (Hardle 1991), 272 rows.
write.csv(datasets::faithful, file.path(out, "faithful.csv"), row.names = FALSE, quote = FALSE)
