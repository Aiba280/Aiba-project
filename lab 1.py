from typing import Callable


def analyze_text(text):
    vowels = "aeiou"
    unique_vowels = []
    words = []
    cleaned = ""

    for char in text.lower():
        if char.isalpha():
            cleaned += char
            if char in vowels and char not in unique_vowels:
                unique_vowels.append(char)
        else:
            cleaned += " "

    current_word = ""

    for char in cleaned:
        if char != " ":
            current_word += char
        else:
            if current_word != "":
                if (len(current_word) >= 5 and
                    current_word[0] == current_word[-1] and
                    current_word not in words):
                    words.append(current_word)
                current_word = ""

    if current_word != "":
        if (len(current_word) >= 5 and
            current_word[0] == current_word[-1] and
            current_word not in words):
            words.append(current_word)

    return len(unique_vowels), " ".join(words)


process_string = lambda s: " ".join(
    filter(
        lambda w: len(w) % 2 == 0,
        map(
            lambda w: w[::-1],
            filter(lambda w: not any(c.isdigit() for c in w), s.split())
        )
    )
)


def top_k_words(text, k):
    text = text.lower()
    cleaned = ""

    for char in text:
        if char.isalpha() or char == " ":
            cleaned += char
        else:
            cleaned += " "

    words = cleaned.split()
    freq = {}

    for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1

    items = list(freq.items())
    items.sort(key=lambda x: (-x[1], x[0]))

    result = []
    for i in range(min(k, len(items))):
        result.append(items[i][0])

    return result
find_words: Callable[..., dict] = lambda text: ' '.join(word.lower() for word in text.split() if len([c for c in word if c.isupper()]) == 1 and word.index(next(c for c in word if c.isupper())) != 0 and word.index(next(c for c in word if c.isupper())) != len(word) - 1)
def compress_text(text):
    compressed = ""
    count = 1
    for i in range(1, len(text)):
        if text[i].lower() == text[i-1].lower():
            count += 1
        else:
            if count == 1:
                compressed += text[i-1]
            else:
                compressed += text[i-1] + str(count)
            count = 1
    if count == 1:
        compressed += text[-1]
    else:
        compressed += text[-1] + str(count)
    return compressed
import string

def palindrome_words(text):
    text = text.translate(str.maketrans('', '', string.punctuation)).lower()
    words = [word for word in text.split() if word == word[::-1] and len(word) >= 3]
    unique_words = sorted(list(set(words)), key=lambda x: (-len(x), x))
    return unique_words
def alternate_case_blocks(text, n):
    blocks = [text[i:i+n] for i in range(0, len(text), n)]
    result = ""
    for i, block in enumerate(blocks):
        if (i + 1) % 2 == 0:
            result += block.upper()
        else:
            result += block.lower()
    return result
def common_unique_chars(s1, s2):
    unique_chars = []
    for char in s1:
        if char in s2 and char not in unique_chars and char.isalnum():
            unique_chars.append(char)
    return ''.join(unique_chars)
def replace_every_nth(text, n, char):
    result = ""
    count = 0
    for i, c in enumerate(text):
        if c.isalnum():
            count += 1
            if count % n == 0 and (i < 2 or i > len(text) - 3 or not text[i-1].isalnum() or not text[i+1].isalnum()):
                result += char
            else:
                result += c
        else:
            result += c
    return result


def word_pattern_sort(text):
    words = text.split()
    grouped_words = {}
    for word in words:
        length = len(word)
        if length not in grouped_words:
            grouped_words[length] = []
        grouped_words[length].append(word)

    for length in grouped_words:
        grouped_words[length].sort(key=lambda x: (-sum(1 for c in x if c in 'aeiouаеёиоуыэюя'), x))

    sorted_lengths = sorted(grouped_words.keys())
    result = []
    for length in sorted_lengths:
        result.extend(grouped_words[length])

    return result
def transform_list(nums):
    result = []
    for num in nums:
        if num >= 0:
            if num % 2 == 0:
                result.append(num ** 2)
            elif num > 10:
                result.append(sum(int(digit) for digit in str(num)))
            else:
                result.append(num)
    return result


def flatten_and_filter(lst):
    def flatten(lst):
        result = []
        for item in lst:
            if isinstance(item, lst):
                result.extend(flatten(item))
            elif isinstance(item, int):
                result.append(item)
        return result

    flat_list = flatten(lst)
    filtered_list = [num for num in flat_list if num > 0 and num % 4 != 0 and len(str(abs(num))) > 1]
    filtered_list.sort()
    return filtered_list
def max_subarray_sum(nums, k):
    max_sum = None
    for i in range(len(nums) - k + 1):
        subarray = nums[i:i+k]
        if all(num > 0 for num in subarray):
            current_sum = sum(subarray)
            if max_sum is None or current_sum > max_sum:
                max_sum = current_sum
    return max_sum


def longest_increasing_sublist(nums):
    longest_sublist = []
    current_sublist = []

    for i in range(len(nums)):
        if not current_sublist or nums[i] > current_sublist[-1]:
            current_sublist.append(nums[i])
        else:
            if len(current_sublist) > len(longest_sublist):
                longest_sublist = current_sublist
            current_sublist = [nums[i]]

    if len(current_sublist) > len(longest_sublist):
        longest_sublist = current_sublist

    return longest_sublist
import string

def analyze_students(data):
    vowels_set_global = set()
    word_student_count = {}
    processed_students = []
    students_avg = []
    name_length_dict = {}

    for student in data:
        name = student["name"]
        if any(ch.isdigit() for ch in name):
            continue
        name = name.title()

        # --- 2. Обработка оценок ---
        processed = []
        for g in student["grades"]:
            if g <= 0:
                continue
            if g % 2 == 1 and g < 10:  # нечётные < 10
                processed.append(sum(int(d) for d in str(g)))
            elif g % 2 == 0 and g >= 10:  # чётные ≥ 10
                processed.append(g ** 2)
            else:
                processed.append(g)
        comments = " ".join(student["comments"]).lower()

        cleaned = ""
        for ch in comments:
            if ch.isalpha() or ch == " ":
                cleaned += ch
            else:
                cleaned += " "

        words = cleaned.split()

        unique_words = set()
        vowels_local = set()

        for w in words:
            if len(w) >= 4 and w != w[::-1]:
                unique_words.add(w)
                for ch in w:
                    if ch in "aeiou":
                        vowels_local.add(ch)

        vowels_set_global.update(vowels_local)
        for w in unique_words:
            word_student_count[w] = word_student_count.get(w, 0) + 1

        processed_students.append({"name": name, "processed_grades": processed})

        # средний балл
        avg = sum(processed) / len(processed) if processed else 0
        students_avg.append((name, avg))
        name_length_dict.setdefault(len(name), set()).add(name)

    # --- 4. Глобальный словарь слов ---
    word_student_count = {k: v for k, v in word_student_count.items() if v >= 2}
    word_student_count = dict(sorted(word_student_count.items(), key=lambda x: (-x[1], x[0])))
    students_by_avg = [name for name, _ in sorted(students_avg, key=lambda x: (-x[1], x[0]))]
    name_length_dict = {k: sorted(list(v)) for k, v in name_length_dict.items()}

    return {
        "students": processed_students,
        "word_counts": word_student_count,
        "all_vowels": vowels_set_global,
        "students_by_avg": students_by_avg,
        "students_by_name_length": name_length_dict
    }
