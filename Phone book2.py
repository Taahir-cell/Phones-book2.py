def slam_book_entry():
    print("🎉 Welcome to the Slam Book Form! 🎉\n")

    # Basic Info
    name = input("Name: ")
    nickname = input("Nickname: ")
    birthday = input("Birthday (DD/MM/YYYY): ")
    zodiac = input("Zodiac Sign: ")

    # Favorites
    fav_color = input("Favorite Color: ")
    fav_food = input("Favorite Food: ")
    fav_song = input("Favorite Song: ")
    fav_movie = input("Favorite Movie/TV Show: ")
    fav_subject = input("Favorite Subject in School: ")

    # Just for Fun
    laugh_trigger = input("What makes you laugh? ")
    secret_talent = input("Your secret talent: ")
    dream_job = input("Your dream job: ")
    one_word = input("One word that describes you: ")
    animal_identity = input("If you were an animal, you'd be: ")

    # Friendship Zone
    like_about_me = input("What do you like most about me? ")
    first_impression = input("Your first impression of me: ")
    shared_memory = input("A memory we share: ")
    message_for_me = input("A message for me: ")

    # Display the Slam Book Entry
    print("\n📖 Your Slam Book Entry 📖")
    print(f"Name: {name}")
    print(f"Nickname: {nickname}")
    print(f"Birthday: {birthday}")
    print(f"Zodiac Sign: {zodiac}")
    print(f"Favorite Color: {fav_color}")
    print(f"Favorite Food: {fav_food}")
    print(f"Favorite Song: {fav_song}")
    print(f"Favorite Movie/TV Show: {fav_movie}")
    print(f"Favorite Subject: {fav_subject}")
    print(f"What makes you laugh: {laugh_trigger}")
    print(f"Secret Talent: {secret_talent}")
    print(f"Dream Job: {dream_job}")
    print(f"One Word That Describes You: {one_word}")
    print(f"If You Were an Animal: {animal_identity}")
    print(f"What You Like About Me: {like_about_me}")
    print(f"First Impression of Me: {first_impression}")
    print(f"Shared Memory: {shared_memory}")
    print(f"Message for Me: {message_for_me}")

# Run the form
slam_book_entry()
