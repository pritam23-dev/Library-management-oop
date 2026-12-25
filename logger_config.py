import logging

def setup_logger():
    # একটি কাস্টম লগার তৈরি করছি যাতে কনসোলে ডুপ্লিকেট মেসেজ না আসে
    logger = logging.getLogger("LibraryLogger")
    logger.setLevel(logging.INFO)

    # ফাইল হ্যান্ডলার: সব লগ library.log ফাইলে UTF-8 ফরম্যাটে সেভ হবে (যাতে বাংলা লেখা না ভাঙে)
    if not logger.handlers:
        file_handler = logging.FileHandler("library.log", encoding="utf-8")
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
