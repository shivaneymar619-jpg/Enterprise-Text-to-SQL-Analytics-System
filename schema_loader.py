from sqlalchemy import create_engine, MetaData

def get_database_schema(db_path="sqlite:///enterprise_data.db"):
    """
    Connects to the database and extracts the schema (tables and columns)
    to provide context to the LLM.
    """
    engine = create_engine(db_path)
    metadata = MetaData()
    # Reflect all tables
    metadata.reflect(bind=engine)
    
    schema_info = []
    
    for table_name in metadata.tables:
        table = metadata.tables[table_name]
        columns = []
        for column in table.columns:
            columns.append(f"{column.name} ({column.type})")
            
        table_info = f"Table: {table_name}\nColumns: {', '.join(columns)}\n"
        schema_info.append(table_info)
        
    return "\n".join(schema_info)

if __name__ == "__main__":
    # Test loading schema
    print(get_database_schema())
