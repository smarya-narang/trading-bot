import logging

def setup_logger():
    # Create a logger
    logger = logging.getLogger("BinanceFuturesBot")
    logger.setLevel(logging.INFO)

    # Avoid duplicate logs if called multiple times
    if not logger.handlers:
        # Create handlers: one for the console, one for the log file
        c_handler = logging.StreamHandler()
        f_handler = logging.FileHandler('trading_bot.log')

        c_handler.setLevel(logging.INFO)
        f_handler.setLevel(logging.INFO)

        # Create formatting
        log_format = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        c_handler.setFormatter(log_format)
        f_handler.setFormatter(log_format)

        # Add handlers to the logger
        logger.addHandler(c_handler)
        logger.addHandler(f_handler)

    return logger