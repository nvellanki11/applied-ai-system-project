# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

Give your model a short, descriptive name.  
Record Recommendations

---

## 2. Intended Use  

Describe what your recommender is designed to do and who it is for. 

This recommendation tool is used for avid music listeners who have access to a collection of songs and their content-based attributes. Users can input their preferences across multiple aspects of music, and from their dataset a ranking system would be made to recommend them k number of songs to try out.


---

## 3. How the Model Works  

Explain your scoring approach in simple language.  

Genre and mood are the 2 largest indicators of preference in my model. Both are boolean values, contributing a score of 0 or 1, which is weighted highly (genre 0.35, mood 0.25 — 0.6 of total score). Lower weights include an energy score (0.25, based on how close the song's energy is to the user's preference) and an acousticness score (0.15, whether the song's acousticness exceeds 0.5 in the direction the user prefers).

Each preference contributes its weighted subscore to a weighted average; preferences the user didn't specify are excluded, instead of penalized. A song is only recommended if its final score clears a minimum threshold (0.5); songs scoring below that are dropped rather than padding the results to reach k. This means k is a maximum, not a guarantee: I'd rather show fewer recommendations than a bad recommendation that doesn't fit the user's taste. Both the scoring functions and the Recommender class share this exact logic. The class is a thin wrapper that adapts its Song/UserProfile objects into the same score pipeline.


---

## 4. Data  

Describe the dataset the model uses. 

The dataset features 50 songs (I expanded it from the original 20) covering genres such as pop, rock, jazz, lofi, hip-hop, etc. It comes in the form of a csv, and each song has content-based features such as genre, mood, energy, tempo, and more.


---

## 5. Strengths  

Where does your system seem to work well  

My system performs especially well when checking edge cases, including unique user preferences and unexpected inputs. It also does strongly on recommendations that match the user's genre of choice. main.py now has 9 starter profiles across a much wider spread of genres and moods rather than the original 3, so the model's logic is validated against more diverse data. It can also handle a user's custom inputs. The added minimum threshold means the system is now less likely to hand back a song that doesn't actually fit the user's preferences.


---

## 6. Limitations and Bias 

Where the system struggles or behaves unfairly. 

The model's limitations include a lack of language consideration, small dataset (50 songs, still not big enough), and knowledge of only mainstream genres. It would be very harsh on more niche music, which could prevent the user from expanding their taste as their known songs base increases. One more thing is that it doesn't consider explicit music ratings, which could be harmful especiailly if young people are using the tool.

The minimum-score threshold also adds a new constraint: it intentionally trades False Negatives for fewer False Positives, so a user with unusual or very narrow preferences may sometimes get zero recommendations back rather than any semi-accurate ones. That's a reasonable tradeoff for trust, but it means the model can appear unhelpful at times when a loose match would have been preffered.


---

## 7. Evaluation  

How you checked whether the recommender behaved as expected. 

I created a few user profiles of my own, and then asked Claude Code for unexpected user behavior and edge case inputs that could either break the program or silently pass a test incorrectly (false positive).
What surprised me most was that a couple of strange inputs (huge energy numbers, stray spaces like " pop") didn't break the program, but instead produced a worse or invalid recommendation (including scores that could go negative). Those were the worst bugs, since nothing looks broken until you reviewed outputs. I fixed it by capping the energy score at zero and trimming whitespace before comparing genre/mood text.


---

## 8. Future Work  

Ideas for how you would improve the model next.  

I already expanded the dataset from 20 to 50 songs and diversified the genres in main.py, but I would keep growing both further, along with the features considered (ex: tempo, danceability aren't scored yet, only stored). I would also run an error metric to compare a real user's enjoyed songs from their recommendation, to analyze the model's precision and recall, and tune the minimum-score threshold based on real feedback rather than my own intuition. Lastly, I would want to add a way to provide feedback to a user who attempts to build their own profile, as reasoning to justify their recommendations (or lack of in some cases). Should also consider semantic search for genres, moods, etc.


---

## 9. Personal Reflection  

A few sentences about your experience.  

These systems require lots of pieces of data, and even data about that data. The more information a model has the better, as it can make more accurate predictions based off its knowledge base. This is also a much more harmless example of the precision vs recall tradeoff, because whether a user misses out on a good recommendation or finds that they don't like a recommendation, no one is really hurt in the end. However, I'm now curious about how some of the software, like for a generated playlist for you, chooses whether to recommend songs you've played or new songs. I wonder this especially because I feel like Spotify recommends me the same songs some times.