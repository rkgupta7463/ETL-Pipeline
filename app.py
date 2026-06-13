from ETL_scripts import extract,transform,load


def main():
    try:
        ## 1. extract
        extract()
        ## 2. transform
        transform()
        ## 3. load
        load()
    except Exception as e:
        print(f"Exception is {e}")

if __name__=="__main__":
    main()
