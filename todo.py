# todo.py - 简单的待办事项应用

import json
import os

TASKS_FILE = "tasks.json"                                                                                                                                                                           
tasks = []
                                                                                                                                                                                                    
def load_tasks():                                                                                                                                                                                   
    global tasks                                                                                                                                                                                    
    if os.path.exists(TASKS_FILE):                                                                                                                                                                  
        with open(TASKS_FILE, "r", encoding="utf-8") as f:                                                                                                                                          
            tasks = json.load(f)                                                                                                                                                                    
            print(f"已加载 {len(tasks)} 个任务")                                                                                                                                                    
                                                                                                                                                                                                    
def save_tasks():                                                                                                                                                                                   
    with open(TASKS_FILE, "w", encoding="utf-8") as f:                                                                                                                                              
        json.dump(tasks, f, ensure_ascii=False, indent=2)                                                                                                                                           
    print("任务已保存")                                                                                                                                                                             
                                                                                                                                                                                                    
def add_task(title):                                                                                                                                                                                
    tasks.append({"title": title, "done": False})                                                                                                                                                   
    print(f"已添加任务: {title}")                                                                                                                                                                   
    save_tasks()                                                                                                                                                                                    
                                                                                                                                                                                                    
def complete_task(index):                                                                                                                                                                           
    if not isinstance(index, int) or index <= 0:                                                                                                                                                    
        print("无效的任务编号，请输入正整数")                                                                                                                                                       
        return                                                                                                                                                                                      
    if index <= len(tasks):                                                                                                                                                                         
        tasks[index-1]["done"] = True                                                                                                                                                               
        print(f"完成任务: {tasks[index-1]['title']}")                                                                                                                                               
        save_tasks()                                                                                                                                                                                
    else:                                                                                                                                                                                           
        print("无效的任务编号")                                                                                                                                                                     
                                                                                                                                                                                                    
def delete_task(index):                                                                                                                                                                             
    if not tasks:                                                                                                                                                                                   
        print("没有任务可删除")                                                                                                                                                                     
        return                                                                                                                                                                                      
    if 1 <= index <= len(tasks):                                                                                                                                                                    
        removed = tasks.pop(index - 1)                                                                                                                                                              
        print(f"删除任务: {removed['title']}")                                                                                                                                                      
        save_tasks()                                                                                                                                                                                
    else:                                                                                                                                                                                           
        print("无效的任务编号")                                                                                                                                                                     
                                                                                                                                                                                                    
def list_tasks():                                                                                                                                                                                   
    if not tasks:                                                                                                                                                                                   
        print("暂无任务")                                                                                                                                                                           
        return                                                                                                                                                                                      
    for i, task in enumerate(tasks, 1):                                                                                                                                                             
        status = "✓" if task["done"] else " "                                                                                                                                                       
        print(f"{i}. [{status}] {task['title']}")                                                                                                                                                   
                                                                                                                                                                                                    
def search_tasks(keyword, only_undone=False):                                                                                                                                                       
    keyword = keyword.lower()                                                                                                                                                                       
    results = []                                                                                                                                                                                    
    for t in tasks:                                                                                                                                                                                 
        if keyword in t["title"].lower():                                                                                                                                                           
            if only_undone and t["done"]:                                                                                                                                                           
                continue                                                                                                                                                                            
            results.append(t)                                                                                                                                                                       
                                                                                                                                                                                                    
    if not results:                                                                                                                                                                                 
        print("未找到匹配的任务")                                                                                                                                                                   
        return                                                                                                                                                                                      
                                                
    filter_info = "（仅未完成）" if only_undone else ""                                                                                                                                             
    print(f"找到 {len(results)} 个结果{filter_info}:")
    for i, task in enumerate(results, 1):                                                                                                                                                           
        status = "✓" if task["done"] else " "                                                                                                                                                       
        print(f"{i}. [{status}] {task['title']}")                                                                                                                                                   
                                                                                                                                                                                                    
if __name__ == "__main__":                                                                                                                                                                          
    load_tasks()                                                                                                                                                                                    
    add_task("学习Git")                                                                                                                                                                             
    add_task("写Python代码")                                                                                                                                                                        
                                                                                                                                                                                                    
    print("\n--- 测试负数索引 ---")                                                                                                                                                                 
    complete_task(-1)                                                                                                                                                                               
                                                                                                                                                                                                    
    print("\n--- 正常完成任务 ---")                                                                                                                                                                 
    complete_task(1)                                                                                                                                                                                
    list_tasks() 