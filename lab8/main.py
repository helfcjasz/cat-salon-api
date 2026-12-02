import traceback
from langchain_core.messages import HumanMessage
from langgraph.types import Command


from lab8.graph import graph


def main():
    print("ШІ-агент салону грумінгу. З чого почнемо ? (Для закінчення роботи введіть 'вихід')")

    config = {"configurable": {"thread_id": "session_1"}}

    while True:
        try:
            user_input = input(": ").strip()
            if not user_input:
                continue
            if user_input.lower() in {"вихід", "закінчити", "quit", "exit", "stop"}:
                print("до зустрічі")
                break
            result = graph.invoke({"messages": [HumanMessage(content= user_input)]}, config)

            while result.get("__interrupt__"):
                tool_calls = result["__interrupt__"][0].value
                print("\nПотрібне підтвердження дії:")
                for tc in tool_calls:
                    print(f"  - {tc['name']}: {tc['args']}")

                answer = input("Дозволити? (так/ні): ").strip().lower()
                approved = answer in {"так", "yes", "y"}
                result = graph.invoke(Command(resume = approved), config)
            print(f"\nБот: {result['messages'][-1].content}\n")
        except KeyboardInterrupt:
            print("\nРоботу завершено.")
            break
        except Exception as error:
            traceback.print_exc()
            print(f"\nПомилка: {error}\n")



if __name__ == "__main__":
    main()



