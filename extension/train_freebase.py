import itertools
import subprocess

base_cmd = [
    "python", "Graph_Transformer_Networks/prev_GTN/main_sparse.py",
    "--data_path","/workspace/data",
    "--output_path","/workspace/Graph_Transformer_Networks/output",
    "--dataset", "FREEBASE_BOOK",
    "--epoch", "40",
    "--weight_decay", "0.001",
    "--num_channels", "2",
    "--lr", "0.005",
    "--adaptive_lr", "true",
]

lyr = [1,2,3,4]

for ly in lyr:
    cmd = base_cmd + ["--num_layers", str(ly)]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)
