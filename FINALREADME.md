Explicitly name your original project (from Modules 1-3) and provide a 2-3 sentence summary of its original goals and capabilities.

Original project: AI Music Recommender Simulation 
Show 3 from Weeks 6 & 7
The original project was designed to score a collection of songs based on an existing user's profile, rank the songs by score, and recommend the top few. The model takes into account multiple features of each song, including mood, energy level, acoustic preference, and others.


Title and Summary: What your project does and why it matters.

Project Title: Record Recommendations
This project is a step beyond the AI110 Show Project, adding more songs to consider when recommending, and a smarter model that provides refined recommendations. 
This is a significant project because it is a real tool that can and is used by popular music streaming services like Spotify or Apple Music. If it is successful, the data pipeline and processing can be used in other similar systems, such as multimedia or shopping recommendations.


Architecture Overview: A short explanation of your system diagram.

Three classes exist, defining the characteristics of a song, a user profile and reccommendations. These each have a different role in the pipeline, which takes 2 kinds of inputs: song data, in csv format, and user preferences, stored as a python dictionary. These inputs are processed by the model, which scores and ranks songs with the highest score, and the resulting top k songs are printed to the user's console. As per a final case, users can enter their own preferences to build a profile and recieve recommendations.


Setup Instructions: Step-by-step directions to run your code.

Upon forking and cloning the repository to an editor (like VS code), create and activate a Python virtual environment. This is necessary to install dependencies, which are found in the requirements.txt file. The app's code can be found and ran in main.py, and for an in-depth view run the test suite using pytest. Upon running the main.py code, the user (you) will be prompted to answer a few questions to recieve personalized recommendations from the system.


Sample Interactions: Include at least 2-3 examples of inputs and the resulting AI outputs to demonstrate the system is functional.

Standard case Input: User preferences = {'genre': 'pop', 'mood': 'happy', 'energy': 0.8}, k = 5 (max # of songs recommended)
Output: - Sunrise City - Score: 0.99
Because: matches favorite genre (pop); matches favorite mood (happy); close to target energy (0.8 vs 0.82)
- Gym Hero - Score: 0.67
Because: matches favorite genre (pop); close to target energy (0.8 vs 0.93)
- Rooftop Lights - Score: 0.58
Because: matches favorite mood (happy); close to target energy (0.8 vs 0.76)

Edge Case - Unrelated user pref keys are provided, but will be ignored
Input: User preferences = {'genre': 'pop', 'favorite_color': 'blue', 'energy': 0.8} k=5
Output: - Sunrise City - Score: 0.99
Because: matches favorite genre (pop); close to target energy (0.8 vs 0.82)
- Gym Hero - Score: 0.95
Because: matches favorite genre (pop); close to target energy (0.8 vs 0.93)

Custom/Interactive Input - My preferences = {'genre': 'jazz', 'mood': 'chill', 'energy': 0.4, 'likes_acoustic': False} k=3
Output: - Coffee Shop Stories - Score: 0.59
Reason: matches favorite genre (jazz); close to target energy (0.4 vs 0.37)
- Rain on Vinyl - Score: 0.58
Reason: matches favorite genre (jazz); close to target energy (0.4 vs 0.34)
- Slow Burn Theory - Score: 0.58
Reason: matches favorite genre (jazz); close to target energy (0.4 vs 0.33)

Design Decisions: Why you built it this way, and what trade-offs you made.

The model was built with the goal of providing song recommendations to users based on their personal preferences and the qualitative attributes of songs. To prioritize analysis I standardized features across profiles and songs. A major tradeoff I intentionally made was modifying the meaning of the k input; instead of being the number of songs recommended, it is now the MAX number of songs generated. This method decreases the rate of False Positive recommendations outputted at the cost of increased False Negatives. I believe recommending a song that a user won't like is more harmful than missing a recommendation because it will have a larger impact on the user's trust in the model.


Testing Summary: What worked, what didn't, and what you learned.

Initially, the model struggled with many abnormal user inputs; wrong data types, contradicting behaviors, attributes outside the training data's context. I made a series of edits that tackled these edge cases a few at a time, which are documented in main.py. I am proud of how the model handles edge cases now, as I haven't seen the model fail in a while.


Reflection: A brief note on what this project taught you about AI and problem-solving. Your graded responsible-AI reflection — how you collaborated with AI, one helpful and one flawed AI suggestion, and your system's limitations — goes in model_card.md (see Step 5), not here. Reflection content placed only in the README does not earn the reflection points.

This project really showed me that I could get a lot done with an AI assistant, and review its work, without knowing the ins and outs of the codebase. I know Python well enough that I can understand most of the code being generated, and that which I didn't understand I could use context clues provided by AI-generated comments, or have the Assistant explain it to me in a second prompt. Eventually, I just had it explain its process during the code generation stage itself.