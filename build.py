import PyInstaller.__main__

PyInstaller.__main__.run([
    'src/main.py',
    '--onefile',
    '--name', 'wf',
    '--clean',
    '--collect-data', 'lemminflect',  # <-- automatically include all resources
])