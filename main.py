import asyncio
import sys
from counselor import AICounselSystem

async def main():
    if len(sys.argv) > 1:
        user_input = " ".join(sys.argv[1:])
    else:
        print("Welcome to the AI Council.")
        user_input = input("Please state your query: ")

    if not user_input.strip():
        print("No query provided. Exiting.")
        return

    try:
        system = AICounselSystem()

        print(f"\nConsulting the council on: '{user_input}'...\n")

        # Run the process
        result = await system.process_query(user_input)

        # Display individual advice
        for item in result["counsel"]:
            print(f"--- {item['name']} says: ---")
            print(item['advice'])
            print()

        print("=== THE COUNCIL HAS SPOKEN (FUSED RESPONSE) ===")
        print(result["fused_response"])
        print("===============================================")

    except FileNotFoundError:
        print("Error: config.json not found. Please verify the installation.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())
