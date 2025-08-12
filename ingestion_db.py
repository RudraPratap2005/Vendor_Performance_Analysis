{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "8bc0e7f3-d69b-41af-a174-22f1306ca085",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "import os\n",
    "from sqlalchemy import create_engine\n",
    "import logging \n",
    "import time\n",
    "\n",
    "# Ensure the logs folder exists\n",
    "os.makedirs(\"logs\", exist_ok=True)\n",
    "\n",
    "# Logging setup\n",
    "logging.basicConfig(\n",
    "    filename=\"logs/ingestion_db.log\",\n",
    "    level=logging.DEBUG,\n",
    "    format=\"%(asctime)s - %(levelname)s - %(message)s\",\n",
    "    filemode=\"a\"\n",
    ")\n",
    "\n",
    "# Create SQLite engine\n",
    "engine = create_engine('sqlite:///inventory.db')\n",
    "\n",
    "# Function to insert one chunk at a time\n",
    "def ingest_db_in_chunks(csv_path, table_name, engine, chunksize=100000):\n",
    "    try:\n",
    "        for i, chunk in enumerate(pd.read_csv(csv_path, chunksize=chunksize)):\n",
    "            print(f\"✅ Inserting chunk {i + 1} into {table_name} ({chunk.shape[0]} rows)\")\n",
    "            chunk.to_sql(table_name, con=engine, if_exists='append', index=False)\n",
    "        logging.info(f\"✅ Ingestion completed for table '{table_name}'\")\n",
    "    except Exception as e:\n",
    "        logging.error(f\"❌ Error ingesting file {csv_path}: {e}\")\n",
    "\n",
    "# Loop through all CSV files in the folder\n",
    "def load_raw_data():\n",
    "    start = time.time()\n",
    "    data_path = 'data'\n",
    "\n",
    "    for file in os.listdir(data_path):\n",
    "        if file.endswith('.csv'):\n",
    "            csv_path = os.path.join(data_path, file)\n",
    "            table_name = os.path.splitext(file)[0].strip().lower().replace(\" \", \"_\")  # ✅ fixed line\n",
    "            print(f\"\\n📥 Processing file: {file} -> table: {table_name}\")\n",
    "            logging.info(f\"📁 Starting ingestion for file: {file}\")\n",
    "            ingest_db_in_chunks(csv_path, table_name, engine)\n",
    "\n",
    "    end = time.time()\n",
    "    total_time = (end - start) / 60\n",
    "    logging.info(f\"🚀 Ingestion complete in {total_time:.2f} minutes\")\n",
    "\n",
    "if __name__ == '__main__':\n",
    "    load_raw_data()\n"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
