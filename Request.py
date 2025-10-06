import sys 
import json 
from urllib import request , parse , error

def fetch_user_data(username):


    """
    Fetches recent public activity for a given GitHub user.
    
    """
    api_url = f"https://api.github.com/users/{username}/events/public"

    print(f"Fetching data for user: {username}")

    try : 
        with request.urlopen(api_url) as response :
            if response.status == 200 :
                data = response.read().decode()
                events = json.loads(data)
                return events
            else : 
                print(f"Error : Receiverd response Code {response.status}")
                return None
            
    except error.HTTPError as e :
        print(f"Couldnt find user {username} .")
        return None
    except Exception as e :
        print(f"An error occurred: {e}")
        return None




def interface(events):


    """  
    Parses and displays the fetched activity events.
    """
    if not events :
        print("No recent activity founded or user is not public .")
        return
    
    print(" ---- Recent Activity ---- ")

    for event in events[:15]:
        event_type  = event["type"] 
        repo_name = event["repo"]["name"]


        if event_type == "PushEvent":
            comits_count = len(event['payload']['commits'])
            print(f"Pushed {comits_count} comits to {repo_name}")

        elif event_type == "CreateEvent":   
            ref_type = event['payload']['ref_type']
            print(f"Created {ref_type} in {repo_name}")

        elif event_type == "IssuedEvent":
            action = event['payload']['action']
            issue_title = event['payload']['issue']['title']
            print(f"{action.capitalize()} issue '{issue_title}' in {repo_name}")

        elif event == 'WatchEvent':
            action = event['payload']['action']
            print(f"Started a Repostry {repo_name}")

        elif event_type == 'ForkEvent':
            print(f"Forked {repo_name}")
        
        elif event_type == 'pullRequestEvent':
            action = event['payload']['action']
            pr_title = event['payload']['action']['title']
            print(f"{action.capitalized()} Pull request '{pr_title}' in {repo_name}")

        