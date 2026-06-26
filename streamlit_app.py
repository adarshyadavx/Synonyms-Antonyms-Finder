import streamlit as st
from nltk.corpus import wordnet

# Configure the Streamlit page
st.set_page_config(page_title="Synonyms & Antonyms Finder", layout="centered")

# Title
st.title("🔍 Synonyms & Antonyms Finder")
st.write("Find synonyms, antonyms, and definitions for any word!")

# Input section
col1, col2 = st.columns([3, 1])
with col1:
    word = st.text_input("Enter a word:", placeholder="Type a word here...")

with col2:
    st.write("")  # Add spacing to align with input
    search_button = st.button("Search", use_container_width=True)

# Process search
if search_button or word:
    if word:
        # Find synonyms, antonyms, and definitions
        synonyms = []
        antonyms = []
        definitions = []
        
        for syn in wordnet.synsets(word):
            definitions.append(syn.definition())
            for lemma in syn.lemmas():
                synonyms.append(lemma.name().replace('_', ' '))
                if lemma.antonyms():
                    antonyms.append(lemma.antonyms()[0].name().replace('_', ' '))
        
        # Remove duplicates and sort
        synonyms = sorted(set(synonyms))
        antonyms = sorted(set(antonyms))
        definitions = list(set(definitions))
        
        # Display results
        st.success(f"Results for: **{word}**")
        
        # Synonyms section
        st.subheader("📚 Synonyms")
        if synonyms:
            for synonym in synonyms:
                st.write(f"• {synonym}")
        else:
            st.info("No synonyms found.")
        
        # Antonyms section
        st.subheader("🔄 Antonyms")
        if antonyms:
            for antonym in antonyms:
                st.write(f"• {antonym}")
        else:
            st.info("No antonyms found.")
        
        # Definitions section
        st.subheader("📖 Definitions")
        if definitions:
            for i, definition in enumerate(definitions, 1):
                st.write(f"{i}. {definition}")
        else:
            st.info("No definitions found.")
    else:
        st.warning("Please enter a word to search!")
