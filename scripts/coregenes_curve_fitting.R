# R curve fitting for core genes
library(ggplot2)
library(minpack.lm)

setwd("/home/miculanl/CMG_proj/SGB5825/roary_out/")

# Load Roary Core Gene Data
file_path <- "number_of_conserved_genes.Rtab"
df <- read.table(file_path, header=FALSE)

# Compute average core genes per genome subset
num_genomes <- seq(1, ncol(df))  # Assuming columns represent genome subsets
core_genes <- colMeans(df)  # Average core gene count per genome subset

# Combine into a data frame
data <- data.frame(num_genomes, core_genes)

# Define models
power_law <- function(x, a, b) {
  a * x^b
}

exp_decay <- function(x, a, b, c) {
  a * exp(-b * x) + c
}

# Fit power-law model
power_fit <- nlsLM(core_genes ~ power_law(num_genomes, a, b),
                   data = data, start = list(a = max(core_genes), b = -0.5))

# Fit exponential decay model
exp_fit <- nlsLM(core_genes ~ exp_decay(num_genomes, a, b, c),
                 data = data, start = list(a = max(core_genes), b = 0.1, c = min(core_genes)))

# Plot the results
ggplot(data, aes(x = num_genomes, y = core_genes)) +
  geom_point() +
  geom_line(aes(y = predict(power_fit)), color = "blue", linetype="dashed") +
  labs(x = "Number of Genomes", y = "No. Conserved Genes",
       title = "Fitted Conserved Genes Curve (Power)") +
  theme_minimal()
ggsave("conserved_gene_fitting_power.pdf", width=5, height = 3)

ggplot(data, aes(x = num_genomes, y = core_genes)) +
  geom_point() +
  geom_line(aes(y = predict(exp_fit)), color = "red", linetype="dotted") +
  labs(x = "Number of Genomes", y = "No. Conserved Genes",
       title = "Fitted Conserved Genes Curve (Exp)") +
  theme_minimal()
ggsave("conserved_gene_fitting_exp.pdf", width=5, height = 3)


# Compare models using AIC
AIC(power_fit, exp_fit)
