import asyncio
from mavsdk import System

async def run():
    drone = System()
    await drone.connect(system_address="udpin://0.0.0.0:14540")

    print("Waiting for drone to connect...")
    async for state in drone.core.connection_state():
        if state.is_connected:
            print("Drone connected!")
            break

    print("Waiting for drone to have a global position estimate...")
    async for health in drone.telemetry.health():
        if health.is_global_position_ok and health.is_home_position_ok:
            print("Global position estimate OK")
            break
        else:
            await asyncio.sleep(1)

    # --- THIS IS THE FIX ---
    print("Waiting for 1 second for system to settle...")
    await asyncio.sleep(1)
    # -----------------------

    print("Arming drone...")
    await drone.action.arm()

    print("Taking off...")
    await drone.action.set_takeoff_altitude(10.0)
    await drone.action.takeoff()

    await asyncio.sleep(15)

    print("Landing...")
    await drone.action.land()

if __name__ == "__main__":
    asyncio.run(run())
