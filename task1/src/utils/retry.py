import time
def with_retry(func,retries=3,delay=1):
    for attempt in range(retries):
        try:
            return func()
        except Exception as e:
            if attempt<retries -1:
                time.sleep(delay)
            else:
                raise e
            