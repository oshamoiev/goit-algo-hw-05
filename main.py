import timeit
from reader.file_reader import read_file
from search.boyer_moore_search import boyer_moore_search
from search.kmp_search import kmp_search
from search.rabin_rarp_search import rabin_karp_search


article_1_path = "articles/article_1.txt"
existing_pattern_1 = "алгоритми"
fictional_pattern_1 = "квантовий комп'ютер"
article_1 = "Article 1"

article_2_path = "articles/article_2.txt"
existing_pattern_2 = "рекомендаційна система"
fictional_pattern_2 = "штучний інтелект майбутнього"
article_2 = "Article 2"
article_2_encoding = "cp1251"

test_iterations = 1000


def main():
    article_1_string = read_file(article_1_path, article_2_encoding)
    article_2_string = read_file(article_2_path)

    if not article_1_string or not article_2_string:
        print("Error: Could not read one or both articles")
        return

    algorithms = {
        "Boyer-Moore": boyer_moore_search,
        "Knuth-Morris-Pratt": kmp_search,
        "Rabin-Karp": rabin_karp_search
    }

    test_configs = [
        (article_1, article_1_string, existing_pattern_1, "existing"),
        (article_1, article_1_string, fictional_pattern_1, "fictional"),
        (article_2, article_2_string, existing_pattern_2, "existing"),
        (article_2, article_2_string, fictional_pattern_2, "fictional")
    ]

    results = {}

    for article_name, text, pattern, pattern_type in test_configs:
        print(f"\n--- {article_name} - {pattern_type.upper()} pattern: '{pattern}' ---")

        article_results = {}

        for algo_name, algo_func in algorithms.items():
            execution_time = timeit.timeit(lambda func=algo_func: func(text, pattern), number=test_iterations)

            result = algo_func(text, pattern)
            found = "FOUND" if result != -1 else "NOT FOUND"

            article_results[algo_name] = execution_time

            print(f"{algo_name:20} | Time: {execution_time:.6f}s | Result: {found}")

        fastest_algo = min(article_results.items(), key=lambda x: x[1])
        print(f"Fastest: {fastest_algo[0]} ({fastest_algo[1]:.6f}s)")

        key = f"{article_name}_{pattern_type}"
        results[key] = article_results

    for article in [article_1, article_2]:
        print(f"\n{article} Results:")

        article_times = {}
        for algo in algorithms.keys():
            total_time = (results[f"{article}_existing"][algo] + results[f"{article}_fictional"][algo])
            article_times[algo] = total_time

        fastest = min(article_times.items(), key=lambda x: x[1])
        print(f"  Fastest overall: {fastest[0]} ({fastest[1]:.6f}s total)")

    print("\nOverall Analysis Across Both Articles:")

    overall_times = {}
    for algo in algorithms.keys():
        total_time = sum(results[key][algo] for key in results.keys())
        overall_times[algo] = total_time

    fastest_overall = min(overall_times.items(), key=lambda x: x[1])

    print(f"  Fastest algorithm overall: {fastest_overall[0]} ({fastest_overall[1]:.6f}s total)")


if __name__ == '__main__':
    main()
