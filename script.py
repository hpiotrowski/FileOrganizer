import os
import shutil
import time
dir='target_directory'
files=os.listdir(dir)
for f in files:
    print(f)
##sort files to subdirectories

def ensure_dir_exists(path):
    if not os.path.exists(path):
        os.makedirs(path)


for f in files:
    full_path=os.path.join(dir,f)
    if os.path.isfile(full_path):
        extension = os.path.splitext(f)[1]
        print(extension)
        if extension == '.jpg' or extension == '.png' or extension == '.jpeg':
            ensure_dir_exists(os.path.join(dir,'images'))
            shutil.move(full_path,os.path.join(dir,'images',f))
        elif extension == '.mp4' or extension == '.mov' or extension == '.avi':
            ensure_dir_exists(os.path.join(dir,'videos'))
            shutil.move(full_path,os.path.join(dir,'videos',f))
        elif extension == '.mp3' or extension == '.wav' or extension == '.ogg':
            ensure_dir_exists(os.path.join(dir,'audio'))
            shutil.move(full_path,os.path.join(dir,'audio',f))
        elif extension == '.doc' or extension == '.docx' or extension == '.txt':
            ensure_dir_exists(os.path.join(dir,'documents'))
            shutil.move(full_path,os.path.join(dir,'documents',f))
        elif extension == '.xls' or extension == '.xlsx' or extension == '.csv':
            ensure_dir_exists(os.path.join(dir,'spreadsheets'))
            shutil.move(full_path,os.path.join(dir,'spreadsheets',f))
        elif extension == '.ppt' or extension == '.pptx':
            ensure_dir_exists(os.path.join(dir,'presentations'))
            shutil.move(full_path,os.path.join(dir,'presentations',f))
        else:
            ensure_dir_exists(os.path.join(dir,'other'))
            shutil.move(full_path,os.path.join(dir,'other',f))

##clear downloads directory older than 14 days
downloads_dir='donwloads_directory'
downloads_files=os.listdir(downloads_dir)
for f in downloads_files:
    full_path=os.path.join(downloads_dir,f)
    if os.path.isfile(full_path):
        if os.path.getmtime(full_path) < time.time() - 14 * 24 * 60 * 60:
            os.remove(full_path)
    elif os.path.isdir(full_path):
        if os.path.getmtime(full_path) < time.time() - 14 * 24 * 60 * 60:
            shutil.rmtree(full_path)
