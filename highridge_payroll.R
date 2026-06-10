# Highridge Construction Company - Weekly Payment Processing System
# Author: [Nwachukwu Chinedu Williams]
# Course: [Progamming in python and R]
# Assignment: Module 1 Assignment

# Description:
# This program dynamically creates a list of 400 workers, processes their weekly
# payment slips, assigns employee levels based on salary and gender, and saves
# the payment slips to a text file.

assign_employee_level <- function(salary, gender) {
  level <- "Unassigned"

  if (salary > 10000 && salary < 20000) {
    level <- "A1"
  }

  if (salary > 7500 && salary < 30000 && tolower(gender) == "female") {
    level <- "A5-F"
  }

  return(level)
}

generate_workers <- function(num_workers = 400) {
  worker_id <- 1:num_workers
  name <- paste0("Worker_", worker_id)
  gender <- sample(c("Male", "Female"), num_workers, replace = TRUE)
  salary <- sample(5000:35000, num_workers, replace = TRUE)

  workers <- data.frame(
    worker_id = worker_id,
    name = name,
    gender = gender,
    salary = salary,
    stringsAsFactors = FALSE
  )

  return(workers)
}

create_payment_slips <- function(workers) {
  slips <- c()

  for (i in 1:nrow(workers)) {
    tryCatch({
      name <- workers$name[i]
      gender <- workers$gender[i]
      salary <- workers$salary[i]

      if (!is.numeric(salary)) {
        stop(paste("Invalid salary for", name))
      }

      if (salary < 0) {
        stop(paste("Salary cannot be negative for", name))
      }

      employee_level <- assign_employee_level(salary, gender)

      slip <- paste(
        "Payment Slip\n",
        "-------------------------\n",
        "Worker ID      :", workers$worker_id[i], "\n",
        "Worker Name    :", name, "\n",
        "Gender         :", gender, "\n",
        "Weekly Salary  : $", format(salary, big.mark = ",", scientific = FALSE), ".00\n",
        "Employee Level :", employee_level, "\n",
        "-------------------------\n",
        sep = ""
      )

      slips <- c(slips, slip)

    }, error = function(e) {
      message(paste("Error processing worker", i, ":", e$message))
    })
  }

  return(slips)
}

save_payment_slips <- function(slips, filename = "payment_slips_R.txt") {
  tryCatch({
    writeLines(slips, con = filename)
    message(paste("Payment slips successfully saved to", filename))
  }, error = function(e) {
    message(paste("Error saving payment slips:", e$message))
  })
}

main <- function() {
  tryCatch({
    workers <- generate_workers(400)
    slips <- create_payment_slips(workers)
    save_payment_slips(slips)

    message(paste("Total workers processed:", nrow(workers)))
    message(paste("Total payment slips generated:", length(slips)))
  }, error = function(e) {
    message(paste("An error occurred in the payroll system:", e$message))
  })
}

main()