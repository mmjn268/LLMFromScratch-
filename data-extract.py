import os
from tqdm impoort tqdm
import concurrent.futures
import random
import pyarrow.parquet as pq

def process_file(args):
    directory, filename, output_file, vocab = args
    file_path = os.path.join(directory, filename)

    table = pq.read_table(file_path, columns=["text"])
    texts = table.column("text").to_pylist()

    with open(output_file, "a", encoding="utf-8") as outfile:
        outfile.write("\n".join(texts) + "\n")

    characters = set("\n".join(texts))
    return characters

def parquet_files_in_dir(directory):
    return [
        filename for filename in os.listdir(directory)
        if filename.endswith(".parquet")
        and os.path.isfile(os.path.join(directory, filename))
    ]

def process_files_in_parallel(files, folder_path, output_file):
    vocab = set()
    with concurrent.futures.ProcessPoolExecutor(max_workers=4) as executor:
        args = [(folder_path, filename, output_file, vocab) for filename in files]
        for characters in tqdm(executor.map(process_file, args), total=len(files)):
            vocab.update(characters)
    return vocab

folder_path = '/Users/mazhynuinu/Desktop/Python Testing/fcc-gpt-course/openwebtext/plain_text/'
output_file_train = "output_train.txt"
output_file_val = "output_val.txt"
vocab_file = "vocab.txt"

files = parquet_files_in_dir(folder_path)

total_files = len(files)
# Inspect the structure of the first Parquet file

print("Parquet file schema:")
print(parquet_file.schema)

if __name__ == '__main__':

    # Split the files into training and validation
    split_index = int(total_files * 0.9)
    files_train = files[:split_index]
    files_val = files[split_index:]

    # Sampling 1% of the files
    sample_rate = 0.01

    files_train_sampled = random.sample(
        files_train,
        max(1, int(len(files_train) * sample_rate))
    )

    files_val_sampled = random.sample(
        files_val,
        max(1, int(len(files_val) * sample_rate))
    )

    # Empty output files
    open(output_file_train, 'w').close()
    open(output_file_val, 'w').close()

    # Process training files
    vocab_train = process_files_in_parallel(
        files_train_sampled, folder_path, output_file_train
    )

    # Process validation files
    vocab_val = process_files_in_parallel(
        files_val_sampled, folder_path, output_file_val
    )

    # Combine vocabularies
    vocab = vocab_train.union(vocab_val)

    with open(vocab_file, "w", encoding="utf-8") as vfile:
        for char in sorted(vocab):
            vfile.write(char + '\n')