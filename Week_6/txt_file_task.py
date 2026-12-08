#%%
def cwd():
    import os

    path = os.getcwd()
    print(f"Current working directory: {path}")

    print("The Directory contains the following files:")
    for file in os.listdir(path):
        print(file)
# %%
def run():
    print("Processing...")
    cwd()

