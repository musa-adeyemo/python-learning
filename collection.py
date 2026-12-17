import time

fruits = ["pineapple","Mango","Apple","Orange","Banana"]

for fruit in fruits:
    print(f"\r{fruit:<10}", end="", flush=True)
    time.sleep(1)