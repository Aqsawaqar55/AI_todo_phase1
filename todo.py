import os
from datetime import datetime

# --- HACKATHON CONFIGURATION ---
# Directories to ignore to keep the output clean and relevant
IGNORE_DIRS = {
    'node_modules', '.git', '.next', '__pycache__', 'dist', 'build', 
    '.vscode', 'venv', 'env', '.idea', 'coverage', '.venv', '.spec-kit'
}

# Files that don't contain logic or specifications
IGNORE_FILES = {
    'package-lock.json', 'yarn.lock', 'pnpm-lock.yaml', '.DS_Store', 
    'thumbs.db', 'bun.lockb', '.env'
}

# Extensions relevant to the Evolution of Todo Hackathon
ALLOWED_EXTENSIONS = {
    '.py', '.js', '.jsx', '.ts', '.tsx', '.html', '.css', 
    '.json', '.md', '.yaml', '.yml', '.toml', '.sql'
}

def collect_hackathon_assets(source_path, output_file):
    source_path = os.path.abspath(source_path)
    
    if not os.path.exists(source_path):
        print(f"❌ Error: Path '{source_path}' not found!")
        return

    with open(output_file, 'w', encoding='utf-8') as outfile:
        print(f"🔍 Scanning Hackathon Project: {source_path}...")
        
        # Add a Header for the Reviewer/Claude
        outfile.write(f"HACKATHON PROJECT EXPORT - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        outfile.write(f"PROJECT PATH: {source_path}\n")
        outfile.write(f"{'='*60}\n\n")

        file_count = 0
        
        for root, dirs, files in os.walk(source_path):
            # Apply Directory Filtering
            dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
            
            for file in files:
                if file in IGNORE_FILES:
                    continue
                
                _, ext = os.path.splitext(file)
                if ext.lower() not in ALLOWED_EXTENSIONS:
                    continue
                
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, source_path)
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as infile:
                        content = infile.read()
                        
                        # Formatting: Makes it easier for AI to parse file boundaries
                        outfile.write(f"\n--- START FILE: {rel_path} ---\n")
                        outfile.write(content)
                        outfile.write(f"\n--- END FILE: {rel_path} ---\n")
                        
                        file_count += 1
                        print(f"✅ Indexed: {rel_path}")
                except Exception as e:
                    print(f"⚠️ Skipped {rel_path}: {e}")

    print(f"\n🎉 Done! {file_count} files bundled into: {output_file}")

if __name__ == "__main__":
    print("🚀 EVOLUTION OF TODO: Project Bundler")
    print("Use this to gather your Specs and Code for Claude Code sessions.")
    
    path_input = input("\nEnter project folder path (or press Enter for current): ").strip()
    target_folder = path_input if path_input else "."
    
    # Cleaning path from quotes
    target_folder = target_folder.replace('"', '').replace("'", "")
    
    output_name = f"hackathon_bundle_{datetime.now().strftime('%m%d_%H%M')}.txt"
    collect_hackathon_assets(target_folder, output_name)
    
    input("\nPress Enter to close...")