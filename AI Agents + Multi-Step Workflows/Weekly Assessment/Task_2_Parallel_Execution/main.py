
import asyncio
import random
import time

from async_tools import (
    get_order,
    get_customer,
    check_policy
)


MAX_RETRIES = 2


# -----------------------------------------
# PART 1: Sequential execution
# -----------------------------------------

async def sequential_execution():

    start = time.perf_counter()

    order = await get_order(1042)
    customer = await get_customer(5)
    policy = await check_policy(1042)

    elapsed = time.perf_counter() - start

    return elapsed, order, customer, policy


# -----------------------------------------
# PART 2: Parallel execution
# -----------------------------------------

async def parallel_execution():

    start = time.perf_counter()

    order, customer, policy = await asyncio.gather(
        get_order(1042),
        get_customer(5),
        check_policy(1042)
    )

    elapsed = time.perf_counter() - start

    return elapsed, order, customer, policy


# -----------------------------------------
# PART 3: Error recovery with retries
# -----------------------------------------

async def execute_with_retry(
    tool_name,
    tool_function,
    fail_tool,
    failure_state
):

    for attempt in range(MAX_RETRIES + 1):

        try:

            # Simulate a random timeout failure once
            if (
                tool_name == fail_tool
                and not failure_state["failed"]
            ):

                failure_state["failed"] = True

                raise TimeoutError("timeout")

            # Execute the tool
            result = await tool_function()

            # Display retry success
            if attempt > 0:
                print(
                    f"retry {attempt} succeeded"
                )

            return result

        except Exception as error:

            # Return error as an observation
            observation = {
                "tool": tool_name,
                "error": str(error),
                "attempt": attempt + 1
            }

            print(
                f"Tool failed: {error} "
                f"-> retry {attempt + 1}"
            )

            # Stop after maximum retries
            if attempt == MAX_RETRIES:

                print(
                    f"{tool_name} failed after "
                    f"{MAX_RETRIES} retries."
                )

                return observation


# -----------------------------------------
# PART 4: Agent execution
# -----------------------------------------

async def run_agent(run_number):

    print(
        f"\n========== AGENT RUN {run_number} =========="
    )

    # Randomly select one tool to fail
    fail_tool = random.choice([
        "get_order",
        "get_customer",
        "check_policy"
    ])

    failure_state = {
        "failed": False
    }

    print(
        f"Random failure selected: {fail_tool}"
    )

    # Execute all tools concurrently
    order, customer, policy = await asyncio.gather(

        execute_with_retry(
            "get_order",
            lambda: get_order(1042),
            fail_tool,
            failure_state
        ),

        execute_with_retry(
            "get_customer",
            lambda: get_customer(5),
            fail_tool,
            failure_state
        ),

        execute_with_retry(
            "check_policy",
            lambda: check_policy(1042),
            fail_tool,
            failure_state
        )
    )

    # Store observations
    observations = {
        "get_order": order,
        "get_customer": customer,
        "check_policy": policy
    }

    print("\nAgent observations:")

    for tool_name, observation in observations.items():

        print(
            f"{tool_name}: {observation}"
        )

    print(
        f"\nAgent Run {run_number} completed safely."
    )

    return observations


# -----------------------------------------
# PART 5: Main program
# -----------------------------------------

async def main():

    print("CUSTOMER REFUND AGENT")
    print("=" * 45)

    # Compare sequential execution
    sequential_time, _, _, _ = (
        await sequential_execution()
    )

    # Compare parallel execution
    parallel_time, _, _, _ = (
        await parallel_execution()
    )

    print("\nEXECUTION TIME COMPARISON")
    print("-" * 45)

    print(
        f"Sequential: {sequential_time:.2f} seconds"
    )

    print(
        f"Parallel:   {parallel_time:.2f} seconds"
    )

    time_saved = sequential_time - parallel_time

    print(
        f"Time saved: {time_saved:.2f} seconds"
    )

    # Run the agent three times
    print("\nSTARTING THREE ERROR RECOVERY RUNS")

    for run_number in range(1, 4):

        try:

            await run_agent(run_number)

        except Exception as error:

            # Prevent unexpected errors from crashing the agent
            print(
                f"Unexpected error handled: {error}"
            )

    print("\nAll 3 agent runs finished.")
    print("Agent execution completed safely.")


# -----------------------------------------
# Program entry point
# -----------------------------------------

if __name__ == "__main__":

    asyncio.run(main())
