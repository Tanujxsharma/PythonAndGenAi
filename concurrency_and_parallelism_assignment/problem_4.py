import asyncio


async def download_datasets(datasets):
    for dataset in datasets:
        print(f"Downloading {dataset}...")
        await asyncio.sleep(0)
    print("All downloads complete.")

