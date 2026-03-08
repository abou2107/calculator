import questionary

choice = questionary.select(
    "Choose operation:",
    choices=["Add", "Multiply"]
).ask()

period = questionary.checkbox(
    message="Which countries would you like to analyse?",
    choices=["EU5","UK","DE","FR","IT","ES"],
    default="EU5"
).ask()