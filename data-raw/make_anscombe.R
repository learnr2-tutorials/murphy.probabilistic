# Makes inst/tutorials/probability-univariate/data/anscombe.csv from R's
# datasets::anscombe. Run from the package root: Rscript data-raw/make_anscombe.R
a <- datasets::anscombe
d <- do.call(rbind, lapply(1:4, function(i) {
  data.frame(dataset = as.character(as.roman(i)),
             x = a[[paste0("x", i)]],
             y = a[[paste0("y", i)]])
}))
write.csv(d, "inst/tutorials/probability-univariate/data/anscombe.csv",
          row.names = FALSE, quote = FALSE)
