#!/usr/bin/env Rscript
# Generic public-API introspector for an R package: walks exported functions,
# pulls formal arguments plus parsed Rd help (title, description, arguments,
# value), and emits a Markdown table: Function | Input | Output | Description.
#
# Usage: Rscript gen_api_doc_r.R <package> <output.md> [<title>]

args <- commandArgs(trailingOnly = TRUE)
pkg <- args[1]
outfile <- args[2]
title <- if (length(args) >= 3) args[3] else pkg

suppressMessages(library(pkg, character.only = TRUE))

rd_db <- tools::Rd_db(pkg)

get_text <- function(rd_tag) {
  if (is.null(rd_tag)) return("")
  paste(trimws(unlist(lapply(rd_tag, function(x) {
    if (is.list(x)) paste(unlist(x), collapse = "") else as.character(x)
  }))), collapse = " ")
}

clean <- function(s) {
  s <- gsub("\\s+", " ", s)
  trimws(s)
}

truncate_str <- function(s, n = 220) {
  if (is.na(s) || nchar(s) <= n) return(s)
  paste0(substr(s, 1, n - 1), "…")
}

parse_rd <- function(rd) {
  tags <- sapply(rd, attr, "Rd_tag")
  title <- ""
  desc <- ""
  params <- list()
  value <- ""
  for (i in seq_along(rd)) {
    tag <- tags[i]
    if (is.null(tag)) next
    if (tag == "\\title") {
      title <- clean(get_text(rd[[i]]))
    } else if (tag == "\\description") {
      desc <- clean(get_text(rd[[i]]))
    } else if (tag == "\\value") {
      value <- clean(get_text(rd[[i]]))
    } else if (tag == "\\arguments") {
      items <- rd[[i]]
      item_tags <- sapply(items, attr, "Rd_tag")
      for (j in seq_along(items)) {
        if (!is.null(item_tags[j]) && item_tags[j] == "\\item") {
          item <- items[[j]]
          pname <- clean(get_text(item[[1]]))
          pdesc <- clean(get_text(item[[2]]))
          params[[length(params) + 1]] <- list(name = pname, desc = pdesc)
        }
      }
    }
  }
  list(title = title, desc = desc, params = params, value = value)
}

md_escape <- function(s) {
  s <- gsub("\\|", "\\\\|", s)
  gsub("\n", " ", s)
}

exports <- sort(getNamespaceExports(pkg))
exports <- exports[!grepl("^%", exports)]  # drop operators like %>%

lines <- c(
  sprintf("# %s: API Coverage", title),
  "",
  sprintf(
    "Auto-generated from the installed R package (`%s`, via `tools::Rd_db()` + `formals()` introspection) — one row per exported function.",
    pkg
  ),
  "",
  sprintf("## Module `%s`", pkg),
  "",
  "| Function | Input | Output | Description |",
  "|---|---|---|---|"
)

n <- 0
for (fn_name in exports) {
  fn <- tryCatch(get(fn_name, envir = asNamespace(pkg)), error = function(e) NULL)
  if (is.null(fn) || !is.function(fn)) next

  fargs <- tryCatch(names(formals(fn)), error = function(e) character(0))
  sig <- paste0(fn_name, "(", paste(fargs, collapse = ", "), ")")

  rd_name <- paste0(fn_name, ".Rd")
  rd <- rd_db[[rd_name]]
  if (is.null(rd)) {
    # some functions are documented on a shared page (e.g. od2line.Rd covers od2odf too)
    matches <- names(rd_db)[grepl(paste0("(^|[^A-Za-z0-9_])", fn_name, "([^A-Za-z0-9_]|\\.Rd$)"), names(rd_db))]
    if (length(matches) > 0) rd <- rd_db[[matches[1]]]
  }

  input_col <- if (length(fargs) == 0) "*(none)*" else paste(fargs, collapse = ", ")
  output_col <- ""
  desc_col <- ""

  if (!is.null(rd)) {
    parsed <- parse_rd(rd)
    desc_col <- if (nchar(parsed$desc) > 0) parsed$desc else parsed$title
    output_col <- truncate_str(parsed$value, 200)
    if (length(parsed$params) > 0) {
      parts <- sapply(parsed$params, function(p) {
        sprintf("**%s**: %s", p$name, truncate_str(p$desc, 150))
      })
      input_col <- paste(parts, collapse = "<br>")
    }
  }

  lines <- c(lines, sprintf(
    "| `%s` | %s | %s | %s |",
    md_escape(sig), md_escape(input_col), md_escape(output_col), md_escape(truncate_str(desc_col, 200))
  ))
  n <- n + 1
}

lines <- c(lines, "", sprintf("---\n*Coverage: %d exported functions documented.*", n))

writeLines(lines, outfile)
cat(sprintf("Wrote %s: %d functions\n", outfile, n))
