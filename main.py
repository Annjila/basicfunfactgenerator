
import requests

API_URL = "https://uselessfacts.jsph.pl/api/v2/facts/random"


def generate_fact():

    try:
        response = requests.get(API_URL, timeout=10)

        response.raise_for_status()

        data = response.json()

        fact = data["text"]
        print("Fun fact is readyy!!")
        print(f"\n{fact}")
        

    except requests.exceptions.Timeout:
        print("\nRequest timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        print("\nConnection failed. Check your internet connection.")

    except requests.exceptions.HTTPError:
        print("\nThe API server returned an error.")

    except (ValueError, KeyError):
        print("\nUnable to process the API response.")

    except requests.exceptions.RequestException:
        print("\nSomething went wrong while fetching the fact.")


def main():
    print("##WELCOME TO FUN FACT GENERATOR##")
    
    while True:
        print("\n1. Generate a fun fact")
        print("2. Exit")

        choice = input("\nEnter your choice (1/2): ").strip()

        if choice == "1":
            generate_fact()

        elif choice == "2":
            print("\nThanks for using Fun Fact Generator!")
            print("Keep learning something new every day!")
            break

        else:
            print("\nInvalid choice! Please enter 1 or 2.")


if __name__ == "__main__":
    main()