import streamlit as st 
import requests

st.title("Hadith App ")

hadith=requests.get("https://hadithapi.com/api/books?apiKey=$2y$10$8HUthGOQZHsyUIYsotfNe6V8YImi6bgMs3gpnJgKQ1mZRkYKTmW")
Convert=hadith.json()["books"]

options=[]

for b in Convert:
    options.append(f"{b['bookName']} | {b['bookSlug']}")

itemBook = st.selectbox(
    "Choose the Hadith book",
    options
)

st.write("bookSlug")


meriHChapters =requests.get(f"https://hadithapi.com/api/hadiths/?apiKey=$2y$10$8HUthGOQZHsyUIYsotfNe6V8YImi6bgMs3gpnJgKQ1mZRkYKTmW")

st.write(meriHChapters.status_code)
st.write(meriHChapters.text)

allChapDATA = meriHChapters.json()["chapters"]


optionsChap=[]

for c in allChapDATA:
    optionsChap.append(f"{c["chapterNumber"]} | {c["chapterArabic"]} | {c["chapterUrdu"]}")


itemchap=st.selectbox("choose the Chapters",optionsChap)

chapterNO=itemchap.split(" | ")[0]


hadith= requests.get(f"https://hadithapi.com/api/hadiths/?apiKey=$2y$10$BylaBcXs5Lw7ZOtYmQ3PXO1x15zpp26oc1FeGktdmF6YeYoRd88e&book={bookSlug}&chapter={itemchap}&paginate={100000}")


allHadith =hadith.json()["hadiths"]["data"]


for a in allHadith:
    st.title(a["hadithNumber"])
    st.info(a["hadithArabic"])
    st.success(a["hadithUrdu"])
    st.warning(a["hadithEnglish"])