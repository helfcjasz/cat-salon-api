import yaml
from lab6.readerCSV import CSVreader
from lab6.writerJSON import JSONWriter
from lab6.sql_tool import SQLWriter, SQLReader
from lab6.app import Validation

with open("lab6/config.yaml", "r", encoding="utf-8") as file:
    config = yaml.safe_load(file)


log_path = config["logging"]["error_log_path"]
expired_table = config["database"]["expired_table"]
expired_json_path = config["database"]["expired_json_path"]


if config["input"]["format"] == "csv":
    read = CSVreader(config["input"]["file_path"])
else:
    raise ValueError("Invalid file format")


if config["output"]["format"] == "json":
    write = JSONWriter(config["output"]["file_path"])
else:
    raise ValueError("Invalid file format")

sql_write = SQLWriter()

manager = Validation(reader=read, json_writer=write, sql_writer=sql_write, log_file=log_path)
manager.process()


sql_reader = SQLReader()
expired_data = sql_reader.read_data()

expired_writer = JSONWriter(expired_json_path)
expired_writer.write_data(expired_data)
print(f"Exported {len(expired_data)} expired visits from SQL to {expired_json_path}")