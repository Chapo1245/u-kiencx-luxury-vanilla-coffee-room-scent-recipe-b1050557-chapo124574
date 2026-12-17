import os

ENTRY = (
    "Velvet Cafe Simmer (room scent only)\n"
    "1. Toast 1 tbsp (12 g) basmati rice in a dry pan 3 minutes until pale gold.\n"
    "2. Add rice to 750 ml water with 1 split vanilla pod (3 g, seeds scraped in), "
    "5 g orange peel, no white pith, 2 cracked green cardamom pods, 1 bay leaf, "
    "1 tsp (4 g) dark brown sugar and 0.5 g sea salt.\n"
    "3. Hold at 80-85 C, never boiling, 10 minutes so vanilla blooms first.\n"
    "4. Add 18 g whole medium-roast coffee beans, lightly cracked, for the final 8 minutes; "
    "take the pan off the heat and leave it uncovered in the room. "
    "Top up with 100 ml hot water every 30 minutes; discard after 2 hours. "
    "Do not drink or put on skin.\n"
    "Scent: warm vanilla custard and fresh espresso in equal measure, edged with toasted "
    "biscotti, orange oil and a whisper of bay - the first table at a quiet hotel cafe."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

