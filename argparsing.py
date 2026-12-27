def parse_args(): 
    parser = argparse.ArgumentParser(description='This is a demo program')

    #Adding argument to the parser, specifiyng the expected type, a help message, etc. 
    parser.add_argument('-batch_size', type=str, required=True, help="Please provide a batch_size")

    return parser.parse_args()

def main(): 
    args = parse_args()

    # able to argument in our program 
    print(f"batch_size: {args.bs}")

if __name__ == "__main__": 
    main()
