import sys 
import json 
from urllib import request , parse , error
from Request import fetch_user_data , interface
def main():
    if len(sys.argv) < 2 : 
        print("Usage: python main.py <name>")
        sys.exit(1)

    username = sys.argv[1]

    events = fetch_user_data(username)

    if events: 
        interface(events)



if __name__ == "__main__":
    main()