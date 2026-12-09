import icrawler.builtin
#pip install icrawler bs4 lxml (pillow)

crawler = icrawler.builtin.BingImageCrawler(storage={"root_dir": "hal_train/oh"})
crawler.crawl(keyword="HAL大阪 ビル", max_num=100)

crawler = icrawler.builtin.BingImageCrawler(storage={"root_dir": "hal_train/nh"})
crawler.crawl(keyword="スパイラルタワー", max_num=100)

crawler = icrawler.builtin.BingImageCrawler(storage={"root_dir": "hal_train/th"})
crawler.crawl(keyword="コクーンタワー", max_num=100)
