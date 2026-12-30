
from pathlib import Path

# Existing RAG directory
RAG_ROOT = Path(__file__).resolve().parent

# Folder structure
folder_structure = {
    "01_RAG_Fundamentals": [
        "01_Concepts",
        "02_Notes",
    ],

    "02_Embeddings_and_Semantic_Search": [
        "01_Concepts",
        "02_Algorithms",
        "03_Practical_Implementation",
        "04_Notes",
    ],

    "03_Document_Loading_and_Chunking": [
        "01_Document_Loaders",
        "02_Text_Extraction",
        "03_Chunking_Strategies",
        "04_Metadata",
        "05_Notes",
    ],

    "04_Vector_Stores": [
        "01_Concepts",
        "02_Indexing_Strategies",
        "03_Practical_Implementation",
        "04_Notes",
    ],

    "05_Basic_Retrieval_Techniques": [
        "01_Similarity_Search",
        "02_MMR",
        "03_Hybrid_Search_BM25",
        "04_Ensemble_Retriever",
        "05_Notes",
    ],

    "06_Advanced_Retrieval_Techniques": [
        "01_Contextual_Compression",
        "02_Parent_Document_Retriever",
        "03_Self_Query_Retriever",
        "04_Multi_Query_Retriever",
        "05_Notes",
    ],

    "07_Advanced_RAG_Patterns": [
        "01_RAG_Fusion_RRF",
        "02_HyDE",
        "03_Corrective_RAG_CRAG",
        "04_Self_RAG",
        "05_Graph_RAG",
        "06_Notes",
    ],

    "08_Agentic_RAG_LangGraph": [
        "01_Agentic_RAG_Fundamentals",
        "02_RAG_as_Agent_Tool",
        "03_LangGraph_Fundamentals",
        "04_Agentic_RAG_Design_Patterns",
        "05_Notes",
    ],

    "09_RAG_Evaluation_RAGAS": [
        "01_RAGAS_Fundamentals",
        "02_RAG_Evaluation_Metrics",
        "03_Metric_Implementation",
        "04_RAG_Pipeline_Evaluation",
        "05_Notes",
    ],

    "10_Production_RAG": [
        "01_Pipeline_Optimization",
        "02_Caching_Strategies",
        "03_Cost_Optimization",
        "04_Monitoring_and_Debugging",
        "05_Security_and_Compliance",
        "06_Deployment",
        "07_Notes",
    ],

    "11_RAG_Projects": [
        "01_Hybrid_Search_Engine",
        "02_Advanced_RAG_Application",
        "03_Other_Experiments",
    ],

    "12_Resources_and_Research": [
        "01_Research_Papers",
        "02_Official_Documentation",
        "03_Useful_Links",
    ],
}


def create_rag_folders():
    if not RAG_ROOT.is_dir():
        print(f"Error: RAG directory not found:\n{RAG_ROOT}")
        return

    created_count = 0
    existing_count = 0

    for main_folder, subfolders in folder_structure.items():

        main_path = RAG_ROOT / main_folder
        main_path.mkdir(exist_ok=True)

        for subfolder in subfolders:
            folder_path = main_path / subfolder

            if folder_path.exists():
                existing_count += 1
            else:
                folder_path.mkdir(parents=True)
                created_count += 1

    print("\nRAG folder structure created successfully!")
    print(f"New folders created : {created_count}")
    print(f"Already existed     : {existing_count}")
    print(f"Location            : {RAG_ROOT}")


if __name__ == "__main__":
    create_rag_folders()



from pathlib import Path

# Your script is already inside the RAG folder
RAG_ROOT = Path(__file__).resolve().parent

def add_gitkeep_files():
    count = 0

    for folder in RAG_ROOT.rglob("*"):
        if folder.is_dir():
            gitkeep = folder / ".gitkeep"

            if not gitkeep.exists():
                gitkeep.touch()
                count += 1

    print(f"Created {count} .gitkeep files successfully!")


if __name__ == "__main__":
    add_gitkeep_files()
