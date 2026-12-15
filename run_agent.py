import asyncio

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from dotenv import load_dotenv

from enterprise_ai.agent import root_agent

load_dotenv()

APP_NAME = "enterprise_ai"
USER_ID = "employee_101"

async def main():
    session_service = InMemorySessionService()

    session = await session_service.create_session(
                app_name = APP_NAME,
                user_id = USER_ID
    )

    runner = Runner(
        agent = root_agent,
        app_name = APP_NAME,
        session_service = session_service
    )

    print(f"session id:{session.id}")

    while True:
        user_input = input("\nYou:").strip()

        if user_input == "exit":
            break

        message = types.Content(
            role = "user",
            parts=[
                types.Part(text= user_input)
            ]
        )

        async for event in runner.run_async(
            user_id= USER_ID,
            session_id = session.id,
            new_message = message
        ):
            print("\nEvent Author:", event.author)

            print("Final Response:", event.is_final_response())

            if event.content:
                print("===========Event Content:", event.content,"===========\n")
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        print(
                            f"\n{event.author}: {part.text}"
                        )
        
        # Retrieve the complete session
    stored_session = await session_service.get_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=session.id
    )

    print("\n--- SESSION DETAILS ---")

    print("Session ID:", stored_session.id)

    print("User ID:", stored_session.user_id)

    print("Total Events:", len(stored_session.events))

    print("\n--- CONVERSATION HISTORY ---")

    for event in stored_session.events:

        print("\nAuthor:", event.author)

        if event.content and event.content.parts:

            for part in event.content.parts:

                if part.text:
                    print("Content:", part.text)
    await runner.close()

if __name__ == "__main__":
    asyncio.run(main())
    