import logging

class log_generator_class:
    @staticmethod
    def log_generator_method():
        logfile = logging.FileHandler(".\\Logs\\CredKart_logs.log")
        log_format = logging.Formatter('%(asctime)s - %(levelname)s - %(filename)s - %(lineno)d - %(message)s')
        logfile.setFormatter(log_format)
        logger = logging.getLogger()
        logger.addHandler(logfile)
        logger.setLevel(logging.INFO)
        return logger

