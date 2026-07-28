"""
generate_dataset.py
--------------------
Builds data/movies.csv — a small, curated movie catalog used to power the
content-based recommender. In production this would be swapped for a
larger source such as MovieLens or TMDB, but every field the model relies
on (genres, overview, director, cast, keywords) is kept identical, so
recommender.py does not need to change if the data source grows.

Run directly to regenerate the CSV:
    python data/generate_dataset.py
"""

import csv
import os

MOVIES = [
    # title, year, genres, director, cast, overview
    ("The Matrix", 1999, "Action|Sci-Fi", "Wachowski Sisters", "Keanu Reeves, Laurence Fishburne, Carrie-Anne Moss",
     "A hacker discovers reality is a simulation and joins a rebellion against machine overlords."),
    ("The Matrix Reloaded", 2003, "Action|Sci-Fi", "Wachowski Sisters", "Keanu Reeves, Laurence Fishburne, Carrie-Anne Moss",
     "Neo and the crew of the Nebuchadnezzar dig deeper into the war between humans and machines."),
    ("Inception", 2010, "Action|Sci-Fi|Thriller", "Christopher Nolan", "Leonardo DiCaprio, Joseph Gordon-Levitt, Ellen Page",
     "A thief who steals corporate secrets through dream-sharing technology is given a chance to plant an idea."),
    ("Interstellar", 2014, "Adventure|Drama|Sci-Fi", "Christopher Nolan", "Matthew McConaughey, Anne Hathaway, Jessica Chastain",
     "A team of explorers travel through a wormhole in space to ensure humanity's survival."),
    ("The Dark Knight", 2008, "Action|Crime|Drama", "Christopher Nolan", "Christian Bale, Heath Ledger, Aaron Eckhart",
     "Batman faces the Joker, a criminal mastermind who plunges Gotham into anarchy."),
    ("Batman Begins", 2005, "Action|Crime|Drama", "Christopher Nolan", "Christian Bale, Michael Caine, Liam Neeson",
     "Bruce Wayne trains to become Batman and returns to Gotham to fight corruption and crime."),
    ("Gladiator", 2000, "Action|Drama|History", "Ridley Scott", "Russell Crowe, Joaquin Phoenix, Connie Nielsen",
     "A betrayed Roman general seeks vengeance against the corrupt emperor who murdered his family."),
    ("Blade Runner 2049", 2017, "Action|Drama|Sci-Fi", "Denis Villeneuve", "Ryan Gosling, Harrison Ford, Ana de Armas",
     "A young blade runner unearths a secret that could plunge what's left of society into chaos."),
    ("Dune", 2021, "Adventure|Drama|Sci-Fi", "Denis Villeneuve", "Timothee Chalamet, Rebecca Ferguson, Zendaya",
     "A noble family becomes embroiled in a war for control over a desert planet's valuable resource."),
    ("Arrival", 2016, "Drama|Mystery|Sci-Fi", "Denis Villeneuve", "Amy Adams, Jeremy Renner, Forest Whitaker",
     "A linguist works with the military to communicate with alien visitors after twelve mysterious spacecraft appear."),
    ("The Shawshank Redemption", 1994, "Drama", "Frank Darabont", "Tim Robbins, Morgan Freeman",
     "Two imprisoned men bond over years, finding solace and eventual redemption through acts of common decency."),
    ("The Green Mile", 1999, "Crime|Drama|Fantasy", "Frank Darabont", "Tom Hanks, Michael Clarke Duncan",
     "The lives of guards on death row are affected by one of their charges, a man with a mysterious gift."),
    ("Forrest Gump", 1994, "Drama|Romance", "Robert Zemeckis", "Tom Hanks, Robin Wright",
     "The presidencies of Kennedy and Johnson unfold through the perspective of an Alabama man with a low IQ."),
    ("Cast Away", 2000, "Adventure|Drama", "Robert Zemeckis", "Tom Hanks, Helen Hunt",
     "A FedEx executive undergoes a physical and emotional transformation after crash landing on a deserted island."),
    ("Back to the Future", 1985, "Adventure|Comedy|Sci-Fi", "Robert Zemeckis", "Michael J. Fox, Christopher Lloyd",
     "A teenager is accidentally sent back in time and must ensure his parents fall in love."),
    ("Pulp Fiction", 1994, "Crime|Drama", "Quentin Tarantino", "John Travolta, Uma Thurman, Samuel L. Jackson",
     "The lives of two mob hitmen, a boxer, and a gangster's wife intertwine in four tales of violence and redemption."),
    ("Kill Bill: Vol. 1", 2003, "Action|Crime|Thriller", "Quentin Tarantino", "Uma Thurman, David Carradine",
     "A former assassin wakes from a coma and sets out on a roaring rampage of revenge."),
    ("Django Unchained", 2012, "Drama|Western", "Quentin Tarantino", "Jamie Foxx, Christoph Waltz, Leonardo DiCaprio",
     "A freed slave sets out to rescue his wife from a brutal plantation owner with the help of a bounty hunter."),
    ("Fight Club", 1999, "Drama", "David Fincher", "Brad Pitt, Edward Norton, Helena Bonham Carter",
     "An insomniac office worker forms an underground fight club that evolves into something much more dangerous."),
    ("Se7en", 1995, "Crime|Drama|Mystery", "David Fincher", "Brad Pitt, Morgan Freeman, Gwyneth Paltrow",
     "Two detectives hunt a serial killer who uses the seven deadly sins as his motives."),
    ("The Social Network", 2010, "Biography|Drama", "David Fincher", "Jesse Eisenberg, Andrew Garfield",
     "The story of the founding of Facebook and the lawsuits that followed its success."),
    ("Whiplash", 2014, "Drama|Music", "Damien Chazelle", "Miles Teller, J.K. Simmons",
     "A young drummer enrolls at a music conservatory where his dreams are mentored by an abusive instructor."),
    ("La La Land", 2016, "Comedy|Drama|Music", "Damien Chazelle", "Ryan Gosling, Emma Stone",
     "A jazz pianist and an aspiring actress fall in love while pursuing their dreams in Los Angeles."),
    ("Parasite", 2019, "Comedy|Drama|Thriller", "Bong Joon Ho", "Song Kang-ho, Lee Sun-kyun",
     "Greed and class discrimination threaten the newly formed symbiotic relationship between a poor family and a rich one."),
    ("Snowpiercer", 2013, "Action|Drama|Sci-Fi", "Bong Joon Ho", "Chris Evans, Song Kang-ho",
     "On a perpetually moving train, class warfare, social injustice, and the concept of a utopia are explored."),
    ("Spirited Away", 2001, "Animation|Adventure|Family", "Hayao Miyazaki", "Rumi Hiiragi, Miyu Irino",
     "During her family's move, a sullen girl wanders into a world ruled by gods and witches."),
    ("Howl's Moving Castle", 2004, "Animation|Adventure|Fantasy", "Hayao Miyazaki", "Chieko Baisho, Takuya Kimura",
     "A young woman is turned into an old woman by a witch's curse and seeks refuge in a wizard's moving castle."),
    ("My Neighbor Totoro", 1988, "Animation|Family|Fantasy", "Hayao Miyazaki", "Noriko Hidaka, Chika Sakamoto",
     "Two sisters move to the countryside and befriend a magical forest spirit while their mother recovers from illness."),
    ("Toy Story", 1995, "Animation|Adventure|Comedy", "John Lasseter", "Tom Hanks, Tim Allen",
     "A cowboy doll feels threatened when a new spaceman action figure supplants him as top toy in a boy's room."),
    ("Finding Nemo", 2003, "Animation|Adventure|Family", "Andrew Stanton", "Albert Brooks, Ellen DeGeneres",
     "After his son is captured, a timid clownfish sets out on a journey to bring him home."),
    ("WALL-E", 2008, "Animation|Adventure|Family", "Andrew Stanton", "Ben Burtt, Elissa Knight",
     "A trash-compacting robot left alone on a ruined Earth falls in love with a sleek reconnaissance robot."),
    ("The Avengers", 2012, "Action|Adventure|Sci-Fi", "Joss Whedon", "Robert Downey Jr., Chris Evans, Scarlett Johansson",
     "Earth's mightiest heroes assemble to stop an alien invasion led by the trickster god Loki."),
    ("Avengers: Endgame", 2019, "Action|Adventure|Sci-Fi", "Anthony Russo, Joe Russo", "Robert Downey Jr., Chris Evans",
     "The remaining Avengers assemble once more to reverse the damage caused by Thanos in a final battle."),
    ("Iron Man", 2008, "Action|Adventure|Sci-Fi", "Jon Favreau", "Robert Downey Jr., Gwyneth Paltrow",
     "A billionaire industrialist builds a powered suit of armor to fight evil after being held captive."),
    ("Spider-Man: Into the Spider-Verse", 2018, "Animation|Action|Adventure", "Bob Persichetti", "Shameik Moore, Jake Johnson",
     "Teen Miles Morales becomes Spider-Man and teams up with alternate-dimension versions of the hero to save reality."),
    ("The Lord of the Rings: The Fellowship of the Ring", 2001, "Adventure|Drama|Fantasy", "Peter Jackson", "Elijah Wood, Ian McKellen",
     "A hobbit and eight companions set out to destroy a powerful ring and save Middle-earth."),
    ("The Lord of the Rings: The Two Towers", 2002, "Adventure|Drama|Fantasy", "Peter Jackson", "Elijah Wood, Ian McKellen",
     "The fellowship splits as the fight against the dark lord Sauron continues across Middle-earth."),
    ("Harry Potter and the Sorcerer's Stone", 2001, "Adventure|Family|Fantasy", "Chris Columbus", "Daniel Radcliffe, Emma Watson",
     "An orphaned boy discovers he is a wizard and enrolls at a magical school for his first year."),
    ("Harry Potter and the Chamber of Secrets", 2002, "Adventure|Family|Fantasy", "Chris Columbus", "Daniel Radcliffe, Emma Watson",
     "A dark presence lurking in a school for wizards forces a young wizard to confront a legendary monster."),
    ("Coco", 2017, "Animation|Adventure|Family", "Lee Unkrich", "Anthony Gonzalez, Gael Garcia Bernal",
     "A boy is transported to the Land of the Dead and explores the story of his family across generations."),
    ("Up", 2009, "Animation|Adventure|Comedy", "Pete Docter", "Edward Asner, Jordan Nagai",
     "An elderly widower ties thousands of balloons to his house and flies to South America with an accidental stowaway."),
    ("Inside Out", 2015, "Animation|Comedy|Drama", "Pete Docter", "Amy Poehler, Phyllis Smith",
     "After moving to a new city, a young girl's emotions struggle to guide her through the change."),
    ("The Prestige", 2006, "Drama|Mystery|Sci-Fi", "Christopher Nolan", "Christian Bale, Hugh Jackman",
     "Two rival stage magicians engage in a battle to create the ultimate illusion, with tragic consequences."),
    ("Memento", 2000, "Mystery|Thriller", "Christopher Nolan", "Guy Pearce, Carrie-Anne Moss",
     "A man with short-term memory loss uses notes and tattoos to hunt for the man who killed his wife."),
    ("Oppenheimer", 2023, "Biography|Drama|History", "Christopher Nolan", "Cillian Murphy, Emily Blunt",
     "The story of J. Robert Oppenheimer's role in the development of the atomic bomb during World War II."),
    ("A Beautiful Mind", 2001, "Biography|Drama", "Ron Howard", "Russell Crowe, Jennifer Connelly",
     "A brilliant mathematician struggles with schizophrenia while making groundbreaking contributions to game theory."),
    ("Apollo 13", 1995, "Adventure|Drama|History", "Ron Howard", "Tom Hanks, Kevin Bacon",
     "NASA must devise a survival plan after a moon-bound mission is jeopardized by an oxygen tank explosion."),
    ("The Martian", 2015, "Adventure|Drama|Sci-Fi", "Ridley Scott", "Matt Damon, Jessica Chastain",
     "An astronaut is presumed dead and left behind on Mars, and must find a way to signal Earth that he is alive."),
    ("Alien", 1979, "Horror|Sci-Fi", "Ridley Scott", "Sigourney Weaver, Tom Skerritt",
     "The crew of a commercial spacecraft encounters a deadly lifeform after investigating a distress signal."),
    ("Get Out", 2017, "Horror|Mystery|Thriller", "Jordan Peele", "Daniel Kaluuya, Allison Williams",
     "A young Black man visits his white girlfriend's family estate and uncovers a disturbing secret."),
]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(here, "movies.csv")

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["movie_id", "title", "year", "genres", "director", "cast", "overview"])
        for i, (title, year, genres, director, cast, overview) in enumerate(MOVIES, start=1):
            writer.writerow([i, title, year, genres, director, cast, overview])

    print(f"Wrote {len(MOVIES)} movies to {out_path}")


if __name__ == "__main__":
    main()
