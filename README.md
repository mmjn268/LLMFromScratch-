# LLMFromScratch
I built a LLM from scratch, leveraging Python and Jupyter Notebooks. This repository therefore contains the files and resources I used. While the Language Model was built on an Apple Macbook, therefore not having a GPU ( and CUDA), the code has been written so that those whose operating systems are Windows or have the Intel-Macbooks can use the files too. 

The data used was the OpenWebTextCorpus as well as the novel "The Wizard of Oz", which is under public domain. 

I haven't uploaded the extracted data from the Corpus due to the size. 90% of the data has been split for training purposes, and the remaining 10 to validate the data. The extraction of the .paquets-files happened through using data-extract.py. The files, which emerged from the process ( "output_val.txt" and "output_train.txt") were renamed to "train_split.txt" and "val_split.txt" 

Chatbot.py represents a chatbot from which a user can interact with the Language Model. 



Links: 

Data which has been used: 

[OpenWebTextCorpus](url)


Research, which has been used: 

[Attention Is All You Need ](url)

[A Survey Of Large Language Model](url)

