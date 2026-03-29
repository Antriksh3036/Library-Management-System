import Project1_LibrarySystem as pls
import streamlit as st 

st.title("LIBRARY_MANAGEMENT_SYSTEM")
st.header("THIS WEEK'S TOP BOOKS")
st.header("#1")
col1, col2 = st.columns([1,2])
with col1:
    st.image("https://images1.penguinrandomhouse.com/cover/9780593851098",width=200)
with col2:
    st.subheader("BOOK DESCRIPTION")
    st.subheader("The Crossroads")
    st.write('''Raining here, but I’ve got a cup of hot tea and a Joe Pickett novel, so who has it better than me?” —Stephen King''')

    st.write('''Game warden Joe Pickett fights for his life as his daughters try to uncover who shot him and left him for dead in this riveting new novel from #1 New York Times bestseller C. J. Box.
    Marybeth Pickett gets the call she has always dreaded: her husband Joe is in critical condition with a gunshot wound to the head.
    Joe was found in his pickup at Antler Creek Junction, a crossroads connecting three ranches. Each road leading to a dangerous family. Each family with a different bone to pick with the local game warden. Marybeth and the new sheriff assume that Joe was ambushed by one of the families, but they have no idea which one since Joe didn’t say where he was going or why.
    With Joe unconscious and fighting for his life with Marybeth at his side, Sheridan, April, and Lucy split up and investigate each of families to uncover the truth of what happened to their father, before it’s too late.''')

st.header("#2")
col1, col2 = st.columns([1,2])
with col1:
    st.image("https://images2.penguinrandomhouse.com/cover/9780593160275",width=200)
with col2:
    st.subheader("BOOK DESCRIPTION")
    st.subheader("Vertical Run")
    st.write("NEW YORK TIMES BESTSELLER • “A breathless read” (USA Today) featuring “some of the most ingenious military-techno twists this side of Tom Clancy” (San Francisco Chronicle).")
    st.write('''David Elliot is about to have a very bad day at the office.
Each morning in his forty-fifth floor executive suite, David savors the quiet moments before the workday begins. Until today, when his boss walks in and aims a gun at him, murder glinting in his eye.
For the rest of the day, David will be trapped in a midtown tower with a team of ruthless and professional mercenaries. Everyone he meets—and knows—will try to kill him. They expect him to be dead by lunchtime.
But they’re wrong. 
This is the “killer” workday redefined, a high-stakes and whiplash-paced drama that plays out with an electrifying intensity. You’ll never see the office the same way again.''')

st.header("#3")
col1, col2 = st.columns([1,2])
with col1:
    st.image("https://images4.penguinrandomhouse.com/cover/9781805335436",width=200)
with col2:
    st.subheader("BOOK DESCRIPTION")
    st.subheader("The Man Who Died Seven Times")
    st.write("A subversively cozy Japanese murder mystery with an ingenious Groundhog Day twist: a teenager’s time-loop race to solve—and possibly prevent—his grandfather’s murder!")
    st.write('''Contemporary Japanese legend Yasuhiko Nishizawa makes his English-language debut with this slick, funny murder mystery which adds a sci-fi twist to an age-old setup: a murder in a wealthy family with an inheritance at stake.
Hisataro, a young member of the wealthy Fuchigami family, has a mysterious ability. Every now and then, against his will, he falls into a time-loop in which he is obliged to re-live the same day a total of 9 times. Little does he know how useful this ability will be, until one day, his grandfather mysteriously dies…
As he returns to the day of the murder time and again, Hisataro begins to unravel its secrets. With a sizeable inheritance up for grabs, motives abound, and everyone is a suspect. Can Hisataro solve the mystery of his grandfather’s death before his powers run out?
Written in a witty, lighthearted voice, this clever and playful book will appeal to fans of both traditional murder mysteries as well as readers of cozy mysteries. It’s a delightful treat for fans of the intricate plotting of Agatha Christie, the gentle humor of Richard Osman, and audacious inventiveness of Stuart Turton.''')

