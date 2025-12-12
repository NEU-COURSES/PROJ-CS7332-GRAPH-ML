import itertools
import subprocess

# base_cmd = [
#     "python", "Graph_Transformer_Networks/prev_GTN/main_imdb.py",
#     "--data_path","/workspace/data",
#     "--output_path","/workspace/Graph_Transformer_Networks/output",
#     "--dataset", "IMDB",
#     "--epoch", "40",
#     "--weight_decay", "0.001",
#     "--num_channels", "2",
#     "--lr", "0.005",
#     "--adaptive_lr", "true",
# ]

# lyr = [1,2,3,4]

# for ly in lyr:
#     cmd = base_cmd + ["--num_layers", str(ly)]
#     print("Running:", " ".join(cmd))
#     subprocess.run(cmd, check=True)


base_cmd = [
    "python", "Graph_Transformer_Networks/prev_GTN/main_imdb.py",
    "--data_path","/workspace/data",
    "--output_path","/workspace/Graph_Transformer_Networks/output",
    "--dataset", "IMDB",
    "--epoch", "40",
    "--weight_decay", "0.001",
    "--num_layers", "3",
    "--lr", "0.005",
    "--adaptive_lr", "true",
]

chn = [1,2,3,4]

for ch in chn:
    cmd = base_cmd + ["--num_channels", str(ch)]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)

# base_cmd = [
#     "python", "Graph_Transformer_Networks/prev_GTN/main_sparse.py",
#     "--data_path","/workspace/data",
#     "--output_path","/workspace/Graph_Transformer_Networks/output",
#     "--dataset", "IMDB",
#     "--epoch", "40",
#     "--weight_decay", "0.001",
#     "--num_layers", "3",
#     "--num_channels", "2",
#     "--adaptive_lr", "true",
# ]

# # Example: sweep only learning rate
# lrs = [0.001, 0.003, 0.005, 0.007, 0.01]

# for lr in lrs:
#     cmd = base_cmd + ["--lr", str(lr)]
#     print("Running:", " ".join(cmd))
#     subprocess.run(cmd, check=True)
    