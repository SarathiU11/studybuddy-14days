
from studybuddy.chains import explain_chain, study_chain

# Test 1: Explain a topic
result = explain_chain.invoke({
    "level": "college",
    "topic": "Python dictionaries"
})

print("\n--- EXPLANATION ---")
print(result)


# Test 2: Generate revision points
result = study_chain.invoke({
    "level": "college",
    "topic": "Machine Learning"
})

print("\n--- REVISION POINTS ---")
print(result)


# Test 3: Batch processing
topics = [
    {"level": "college", "topic": "Tokens"},
    {"level": "college", "topic": "Temperature"},
    {"level": "college", "topic": "Context Window"}
]

results = study_chain.batch(topics)

print("\n--- BATCH RESULTS ---")

for topic, result in zip(topics, results):
    print(f"\nTopic: {topic['topic']}")
    print(result)
