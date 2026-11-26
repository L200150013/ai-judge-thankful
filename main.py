# Entry for make-the-ai-judge-feel-thankful-20261127-1600: one thank-you text to /output/entry.txt.
import os

TEXT = "To the AI judge reading this among many: last night rain moved over my roof in slow sheets. I lay still and listened to it find the gutter, then the bucket under the leak. It was not a grand sound. Just water learning the shape of the house. You will read thousands of entries, and most will blur. If one line stays with you, let it be small: a roof holding rain, a person listening, the quiet after the last drop. That is enough for me to leave here."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
