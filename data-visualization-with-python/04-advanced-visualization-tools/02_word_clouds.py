
# ============================================================
# MODULE 4: ADVANCED VISUALIZATION TOOLS
# TOPIC 2: WORD CLOUDS
# ============================================================

import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS

# ------------------------------------------------------------
# 1. Creating sample text
# ------------------------------------------------------------

text = """
Python is a powerful programming language.
Python is widely used in data science and machine learning.
Data science uses Python for data analysis and visualization.
Machine learning helps computers learn from data.
Python provides libraries for machine learning,
data analysis, artificial intelligence and visualization.
Data visualization helps us understand data.
Python is popular among data scientists and developers.
"""

# ------------------------------------------------------------
# 2. Creating a basic Word Cloud
# ------------------------------------------------------------

wordcloud = WordCloud(
    width=1000,
    height=500,
    background_color="white"
).generate(text)

plt.figure(figsize=(12, 6))

plt.imshow(
    wordcloud,
    interpolation="bilinear"
)

plt.axis("off")
plt.title("Word Cloud: Python and Data Science")
plt.show()

# ------------------------------------------------------------
# 3. Removing Common Words (Stop Words)
# ------------------------------------------------------------

# Stop words are common words that often carry little
# meaning for a particular text analysis task.

stopwords = set(STOPWORDS)

wordcloud = WordCloud(
    width=1000,
    height=500,
    background_color="white",
    stopwords=stopwords,
    colormap="viridis"
).generate(text)

plt.figure(figsize=(12, 6))

plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud with Stop Words Removed")
plt.show()

# ------------------------------------------------------------
# 4. Customizing the Word Cloud
# ------------------------------------------------------------

wordcloud = WordCloud(
    width=1200,
    height=600,
    background_color="black",
    colormap="plasma",
    max_words=50,
    min_font_size=10,
    max_font_size=100,
    stopwords=stopwords
).generate(text)

plt.figure(figsize=(14, 7))

plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Customized Word Cloud")
plt.show()

# max_words controls the maximum number of words.
# min_font_size and max_font_size control word sizes.
# colormap changes the color scheme.

# ------------------------------------------------------------
# 5. Understanding Word Frequencies
# ------------------------------------------------------------

word_frequencies = wordcloud.words_

print("Most Frequent Words")
print("-------------------")

for word, frequency in list(word_frequencies.items())[:10]:
    print(f"{word}: {frequency:.3f}")

# WordCloud.words_ contains normalized word frequencies.
# The most frequent word has a normalized value of 1.0.

# ------------------------------------------------------------
# 6. Creating a Word Cloud from Word Frequencies
# ------------------------------------------------------------

custom_frequencies = {
    "Python": 100,
    "Data": 90,
    "Machine Learning": 75,
    "Artificial Intelligence": 65,
    "Visualization": 55,
    "Programming": 45,
    "Statistics": 35,
    "Research": 25
}

wordcloud = WordCloud(
    width=1000,
    height=500,
    background_color="white",
    colormap="cool"
).generate_from_frequencies(custom_frequencies)

plt.figure(figsize=(12, 6))

plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud from Custom Frequencies")
plt.show()

# ------------------------------------------------------------
# END OF WORD CLOUDS
# ============================================================
