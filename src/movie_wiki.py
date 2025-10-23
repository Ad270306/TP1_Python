import json
import os

def load_movie_list(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
            print(f"{len(data)} films chargés depuis {filepath}")
            return data
    except FileNotFoundError:
        print(f"Erreur : le fichier {filepath} est introuvable.")
        return []
    except json.JSONDecodeError:
        print("Erreur : le fichier JSON est mal formé.")
        return []

def classify(movie_list, origin="British"):
    filtered_movies = []
    for movie in movie_list:
        ethnicity = movie.get("Origin", {}).get("Ethnicity", "")
        if ethnicity.lower() == origin.lower():
            filtered_movies.append(movie)
    print(f"{len(filtered_movies)} films trouvés avec origine '{origin}'")
    return filtered_movies

def save_movie_list(movie_list, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(movie_list, file, indent=4, ensure_ascii=False)
        print(f"Fichier enregistré avec succès : {output_path}")

def main():
    input_path = "input/wiki_movie_plots.json"
    output_path = "output/movie_plots.json"
    movies = load_movie_list(input_path)
    if not movies:
        return
    british_movies = classify(movies, "British")
    save_movie_list(british_movies, output_path)

if __name__ == "__main__":
    main()
