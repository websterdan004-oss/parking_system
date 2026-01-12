#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智能停车场管理系统 - GUI主窗口模块

该模块负责实现停车场系统的图形用户界面，基于Tkinter框架开发，提供了友好的操作界面。
主要功能包括：
- 系统登录和权限管理
- 车辆管理（进场、出场、注册、查询）
- 车位管理（分配、释放、添加、编辑、删除）
- 用户管理（添加、编辑、删除、会员管理）
- 费用管理
- 报表统计
- 系统日志查看
- 系统配置和管理

该模块是用户与系统交互的主要界面，提供了直观、易用的操作方式。
"""

import tkinter as tk
from tkinter import ttk, messagebox
import logging
from datetime import datetime
import os

logger = logging.getLogger(__name__)  # 创建当前模块的日志记录器

class MainWindow:
    """
    智能停车场管理系统主窗口类
    
    负责创建和管理系统的GUI界面，包括登录窗口、主标签页、各个功能模块的界面等。
    """
    
    def __init__(self, parking_system):
        """
        初始化主窗口类
        
        Args:
            parking_system: 停车场系统实例，提供对各个功能模块的访问
        """
        self.parking_system = parking_system
        self.root = None  # 主窗口实例
        self.notebook = None  # 标签页控件
        self.current_user = None  # 当前登录用户
        self.frames = {}  # 存储各个功能帧
    
    def run(self):
        """
        启动GUI界面
        
        创建主窗口，设置窗口属性，创建菜单栏和主框架，显示登录窗口，启动主循环。
        """
        logger.info("启动GUI界面")
        try:
            # 创建主窗口
            self.root = tk.Tk()
            self.root.title("智能停车场管理系统")  # 设置窗口标题
            self.root.geometry("1200x800")  # 设置窗口大小
            self.root.resizable(True, True)  # 允许窗口调整大小
            
            # 设置窗口图标（如果有）
            self._set_window_icon()
            
            # 创建菜单栏
            self._create_menu()
            
            # 创建主框架
            self._create_main_frame()
            
            # 创建登录窗口
            self._show_login_window()
            
            # 启动主循环
            self.root.mainloop()
        except Exception as e:
            logger.error(f"GUI启动失败: {e}")
            raise
    
    def stop(self):
        """
        停止GUI界面
        
        关闭主窗口，退出主循环，释放资源。
        """
        logger.info("停止GUI界面")
        if self.root:
            self.root.quit()  # 退出主循环
            self.root.destroy()  # 销毁窗口
    
    def _set_window_icon(self):
        """
        设置窗口图标
        
        这里可以添加自定义窗口图标的设置代码
        """
        # 设置窗口图标（如果有）
        pass
    
    def _create_menu(self):
        """
        创建菜单栏
        
        创建系统的菜单栏，包括文件、系统、帮助等菜单及其菜单项。
        """
        # 创建菜单栏
        menubar = tk.Menu(self.root)
        
        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="退出系统", command=self.stop)  # 退出系统菜单项
        menubar.add_cascade(label="文件", menu=file_menu)  # 添加到菜单栏
        
        # 系统菜单
        system_menu = tk.Menu(menubar, tearoff=0)
        system_menu.add_command(label="系统配置", command=self._show_system_config_window)  # 系统配置菜单项
        system_menu.add_command(label="数据库备份", command=self._show_database_backup_window)  # 数据库备份菜单项
        system_menu.add_command(label="系统状态", command=self._show_system_status_window)  # 系统状态菜单项
        menubar.add_cascade(label="系统", menu=system_menu)  # 添加到菜单栏
        
        # 帮助菜单
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="关于", command=self._show_about_window)  # 关于菜单项
        menubar.add_cascade(label="帮助", menu=help_menu)  # 添加到菜单栏
        
        self.root.config(menu=menubar)  # 将菜单栏添加到主窗口
    
    def _create_main_frame(self):
        """
        创建主框架
        
        创建主框架和标签页控件，添加各个功能模块的标签页。
        """
        # 创建主框架
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)  # 填充整个窗口
        
        # 创建标签页控件
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)  # 填充整个主框架
        
        # 创建各个功能标签页
        self._create_vehicle_management_tab()  # 车辆管理标签页
        self._create_parking_space_tab()  # 车位管理标签页
        self._create_user_management_tab()  # 用户管理标签页
        self._create_fee_management_tab()  # 费用管理标签页
        self._create_report_tab()  # 报表统计标签页
        self._create_log_tab()  # 日志查看标签页
        
        # 默认隐藏所有标签页，登录后显示
        self.notebook.pack_forget()
    
    def _show_login_window(self):
        """
        显示登录窗口
        
        创建并显示系统登录窗口，用于用户身份验证。
        """
        # 创建登录窗口
        self.login_window = tk.Toplevel(self.root)
        self.login_window.title("用户登录")  # 设置登录窗口标题
        self.login_window.geometry("400x300")  # 设置登录窗口大小
        self.login_window.resizable(False, False)  # 禁止调整大小
        
        # 登录窗口居中
        self.login_window.transient(self.root)  # 设置为临时窗口
        self.login_window.grab_set()  # 模态窗口，阻止其他窗口交互
        
        # 创建登录表单
        login_frame = ttk.Frame(self.login_window, padding="20")  # 登录表单框架
        login_frame.pack(fill=tk.BOTH, expand=True)  # 填充登录窗口
        
        # 标题
        title_label = ttk.Label(login_frame, text="智能停车场管理系统", font=("Arial", 16))
        title_label.pack(pady=20)  # 添加标题标签
        
        # 用户名输入区域
        username_frame = ttk.Frame(login_frame)
        username_frame.pack(fill=tk.X, pady=10)  # 水平填充
        
        username_label = ttk.Label(username_frame, text="用户名:", width=10)
        username_label.pack(side=tk.LEFT, padx=5)  # 左侧标签
        
        self.username_entry = ttk.Entry(username_frame)  # 用户名输入框
        self.username_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        self.username_entry.focus()  # 设置焦点
        
        # 密码输入区域
        password_frame = ttk.Frame(login_frame)
        password_frame.pack(fill=tk.X, pady=10)  # 水平填充
        
        password_label = ttk.Label(password_frame, text="密码:", width=10)
        password_label.pack(side=tk.LEFT, padx=5)  # 左侧标签
        
        self.password_entry = ttk.Entry(password_frame, show="*")  # 密码输入框，隐藏输入
        self.password_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 登录按钮
        login_button = ttk.Button(login_frame, text="登录", command=self._handle_login)
        login_button.pack(pady=20, fill=tk.X)  # 垂直间距，水平填充
        
        # 绑定回车键登录
        self.login_window.bind('<Return>', lambda event: self._handle_login())
    
    def _handle_login(self):
        """
        处理登录请求
        
        获取用户名和密码，调用用户管理器进行登录验证，处理登录结果。
        """
        # 处理登录
        username = self.username_entry.get().strip()  # 获取用户名
        password = self.password_entry.get().strip()  # 获取密码
        
        if not username or not password:
            messagebox.showwarning("警告", "请输入用户名和密码")  # 提示输入
            return
        
        try:
            # 调用用户管理器进行登录验证
            self.current_user = self.parking_system.user_manager.login(username, password)
            
            # 登录成功
            self.login_window.destroy()  # 关闭登录窗口
            messagebox.showinfo("成功", f"欢迎回来，{username}！")  # 欢迎消息
            
            # 显示主标签页
            self.notebook.pack(fill=tk.BOTH, expand=True)  # 显示主标签页
            
        except Exception as e:
            messagebox.showerror("错误", f"登录失败: {e}")  # 登录失败提示
    
    def _create_vehicle_management_tab(self):
        """
        创建车辆管理标签页
        
        创建车辆管理功能的标签页，包括车辆进场、出场、注册、查询等功能。
        """
        # 创建车辆管理标签页
        vehicle_frame = ttk.Frame(self.notebook)  # 车辆管理标签页框架
        self.notebook.add(vehicle_frame, text="车辆管理")  # 添加到标签页控件
        
        # 顶部工具栏
        toolbar = ttk.Frame(vehicle_frame)  # 工具栏框架
        toolbar.pack(fill=tk.X, padx=5, pady=5)  # 水平填充，边距
        
        # 车辆进场按钮
        entry_button = ttk.Button(toolbar, text="车辆进场", command=self._show_vehicle_entry_window)
        entry_button.pack(side=tk.LEFT, padx=5)  # 左侧按钮，水平间距
        
        # 车辆出场按钮
        exit_button = ttk.Button(toolbar, text="车辆出场", command=self._show_vehicle_exit_window)
        exit_button.pack(side=tk.LEFT, padx=5)  # 左侧按钮，水平间距
        
        # 车辆注册按钮
        register_button = ttk.Button(toolbar, text="车辆注册", command=self._show_vehicle_register_window)
        register_button.pack(side=tk.LEFT, padx=5)  # 左侧按钮，水平间距
        
        # 刷新按钮
        refresh_button = ttk.Button(toolbar, text="刷新", command=self._refresh_vehicle_table)
        refresh_button.pack(side=tk.LEFT, padx=5)  # 左侧按钮，水平间距
        
        # 搜索框
        search_frame = ttk.Frame(toolbar)  # 搜索框框架
        search_frame.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=5)  # 右侧，水平填充
        
        search_label = ttk.Label(search_frame, text="搜索:")  # 搜索标签
        search_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        self.vehicle_search_var = tk.StringVar()  # 搜索文本变量
        search_entry = ttk.Entry(search_frame, textvariable=self.vehicle_search_var)  # 搜索输入框
        search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 左侧，水平填充
        
        search_button = ttk.Button(search_frame, text="搜索", command=self._search_vehicles)  # 搜索按钮
        search_button.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        # 表格框架
        table_frame = ttk.Frame(vehicle_frame)  # 表格框架
        table_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)  # 填充整个标签页
        
        # 创建表格
        columns = ("id", "车牌号码", "车辆类型", "品牌", "型号", "颜色", "状态", "入场时间", "出场时间", "车位ID")  # 列名
        self.vehicle_tree = ttk.Treeview(table_frame, columns=columns, show="headings")  # 创建树状表格
        
        # 设置列宽
        for col in columns:
            self.vehicle_tree.heading(col, text=col)  # 设置列标题
            self.vehicle_tree.column(col, width=100)  # 设置列宽
        
        # 设置垂直滚动条
        scrollbar_y = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.vehicle_tree.yview)
        self.vehicle_tree.configure(yscroll=scrollbar_y.set)  # 绑定滚动条
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)  # 右侧，垂直填充
        
        # 设置水平滚动条
        scrollbar_x = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.vehicle_tree.xview)
        self.vehicle_tree.configure(xscroll=scrollbar_x.set)  # 绑定滚动条
        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)  # 底部，水平填充
        
        self.vehicle_tree.pack(fill=tk.BOTH, expand=True)  # 填充整个表格框架
        
        # 右键菜单
        self.vehicle_tree.bind("<Button-3>", self._show_vehicle_context_menu)  # 绑定右键菜单事件
        self.vehicle_context_menu = tk.Menu(self.vehicle_tree, tearoff=0)  # 创建右键菜单
        self.vehicle_context_menu.add_command(label="查看详情", command=self._show_vehicle_detail)  # 查看详情菜单项
        self.vehicle_context_menu.add_command(label="编辑车辆", command=self._edit_vehicle)  # 编辑车辆菜单项
        self.vehicle_context_menu.add_command(label="删除车辆", command=self._delete_vehicle)  # 删除车辆菜单项
    
    def _refresh_vehicle_table(self):
        """
        刷新车辆表格
        
        从数据库获取最新车辆数据，更新表格显示。
        """
        # 刷新车辆表格
        # 清空表格
        for item in self.vehicle_tree.get_children():
            self.vehicle_tree.delete(item)  # 删除所有行
        
        # 获取所有车辆
        vehicles = self.parking_system.vehicle_manager.get_all_vehicles()  # 调用车辆管理器获取数据
        
        # 插入数据
        for vehicle in vehicles:
            self.vehicle_tree.insert("", tk.END, values=(
                vehicle.id,
                vehicle.plate_number,
                vehicle.vehicle_type,
                vehicle.brand or "",
                vehicle.model or "",
                vehicle.color or "",
                vehicle.status,
                vehicle.entry_time or "",
                vehicle.exit_time or "",
                vehicle.parking_space_id or ""
            ))  # 插入一行数据
    
    def _search_vehicles(self):
        """
        搜索车辆
        
        根据搜索条件过滤车辆数据，更新表格显示。
        """
        # 搜索车辆
        search_text = self.vehicle_search_var.get().strip()  # 获取搜索文本
        if not search_text:
            self._refresh_vehicle_table()  # 空搜索，刷新全部
            return
        
        # 清空表格
        for item in self.vehicle_tree.get_children():
            self.vehicle_tree.delete(item)  # 删除所有行
        
        # 获取所有车辆
        vehicles = self.parking_system.vehicle_manager.get_all_vehicles()  # 获取所有车辆
        
        # 过滤车辆
        filtered_vehicles = []
        for vehicle in vehicles:
            if search_text in str(vehicle.plate_number) or search_text in str(vehicle.vehicle_type):
                filtered_vehicles.append(vehicle)  # 添加匹配的车辆
        
        # 插入数据
        for vehicle in filtered_vehicles:
            self.vehicle_tree.insert("", tk.END, values=(
                vehicle.id,
                vehicle.plate_number,
                vehicle.vehicle_type,
                vehicle.brand or "",
                vehicle.model or "",
                vehicle.color or "",
                vehicle.status,
                vehicle.entry_time or "",
                vehicle.exit_time or "",
                vehicle.parking_space_id or ""
            ))  # 插入匹配的车辆
    
    def _show_vehicle_context_menu(self, event):
        """
        显示车辆右键菜单
        
        在鼠标右键点击表格时，显示车辆操作的右键菜单。
        """
        # 显示车辆右键菜单
        item = self.vehicle_tree.identify_row(event.y)  # 获取点击的行
        if item:
            self.vehicle_tree.selection_set(item)  # 选中该行
            self.vehicle_context_menu.post(event.x_root, event.y_root)  # 显示右键菜单
    
    def _show_vehicle_detail(self):
        """
        查看车辆详情
        
        显示选中车辆的详细信息。
        """
        # 查看车辆详情
        selected_items = self.vehicle_tree.selection()  # 获取选中的行
        if not selected_items:
            messagebox.showwarning("警告", "请选择一辆车")  # 提示选择车辆
            return
        
        item = selected_items[0]  # 获取第一行
        values = self.vehicle_tree.item(item, "values")  # 获取行数据
        vehicle_id = values[0]  # 获取车辆ID
        
        # 获取车辆详情
        vehicle = self.parking_system.vehicle_manager.get_vehicle_by_id(vehicle_id)  # 调用车辆管理器获取详情
        
        # 显示详情窗口
        detail_window = tk.Toplevel(self.root)  # 创建详情窗口
        detail_window.title(f"车辆详情 - {vehicle.plate_number}")  # 设置窗口标题
        detail_window.geometry("400x300")  # 设置窗口大小
        
        # 创建详情表单
        detail_frame = ttk.Frame(detail_window, padding="20")  # 详情表单框架
        detail_frame.pack(fill=tk.BOTH, expand=True)  # 填充窗口
        
        # 显示车辆信息
        info_text = f"ID: {vehicle.id}\n"
        info_text += f"车牌号码: {vehicle.plate_number}\n"
        info_text += f"车辆类型: {vehicle.vehicle_type}\n"
        info_text += f"品牌: {vehicle.brand or '无'}\n"
        info_text += f"型号: {vehicle.model or '无'}\n"
        info_text += f"颜色: {vehicle.color or '无'}\n"
        info_text += f"状态: {vehicle.status}\n"
        info_text += f"入场时间: {vehicle.entry_time or '无'}\n"
        info_text += f"出场时间: {vehicle.exit_time or '无'}\n"
        info_text += f"车位ID: {vehicle.parking_space_id or '无'}\n"
        info_text += f"创建时间: {vehicle.created_at}\n"
        info_text += f"更新时间: {vehicle.updated_at}\n"
        
        info_label = ttk.Label(detail_frame, text=info_text, justify=tk.LEFT)  # 显示信息
        info_label.pack(fill=tk.BOTH, expand=True)  # 填充表单
    
    def _edit_vehicle(self):
        """
        编辑车辆信息
        
        显示车辆信息编辑窗口，允许修改车辆的类型、品牌、型号、颜色等信息。
        """
        # 编辑车辆信息
        selected_items = self.vehicle_tree.selection()  # 获取选中的行
        if not selected_items:
            messagebox.showwarning("警告", "请选择一辆车")  # 提示选择车辆
            return
        
        item = selected_items[0]  # 获取第一行
        values = self.vehicle_tree.item(item, "values")  # 获取行数据
        vehicle_id = values[0]  # 获取车辆ID
        
        # 获取车辆详情
        vehicle = self.parking_system.vehicle_manager.get_vehicle_by_id(vehicle_id)  # 获取车辆详情
        
        # 显示编辑窗口
        edit_window = tk.Toplevel(self.root)  # 创建编辑窗口
        edit_window.title(f"编辑车辆 - {vehicle.plate_number}")  # 设置窗口标题
        edit_window.geometry("400x300")  # 设置窗口大小
        
        # 创建编辑表单
        edit_frame = ttk.Frame(edit_window, padding="20")  # 编辑表单框架
        edit_frame.pack(fill=tk.BOTH, expand=True)  # 填充窗口
        
        # 车牌号码（只读）
        plate_frame = ttk.Frame(edit_frame)  # 车牌号码框架
        plate_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        plate_label = ttk.Label(plate_frame, text="车牌号码:", width=10)  # 标签
        plate_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        plate_entry = ttk.Entry(plate_frame)  # 输入框
        plate_entry.insert(0, vehicle.plate_number)  # 插入值
        plate_entry.config(state=tk.DISABLED)  # 设置为只读
        plate_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 车辆类型
        type_frame = ttk.Frame(edit_frame)  # 车辆类型框架
        type_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        type_label = ttk.Label(type_frame, text="车辆类型:", width=10)  # 标签
        type_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        type_var = tk.StringVar(value=vehicle.vehicle_type)  # 变量
        type_combo = ttk.Combobox(type_frame, textvariable=type_var, values=["小型车", "大型车", "新能源汽车"])  # 下拉框
        type_combo.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 品牌
        brand_frame = ttk.Frame(edit_frame)  # 品牌框架
        brand_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        brand_label = ttk.Label(brand_frame, text="品牌:", width=10)  # 标签
        brand_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        brand_entry = ttk.Entry(brand_frame)  # 输入框
        brand_entry.insert(0, vehicle.brand or "")  # 插入值
        brand_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 型号
        model_frame = ttk.Frame(edit_frame)  # 型号框架
        model_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        model_label = ttk.Label(model_frame, text="型号:", width=10)  # 标签
        model_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        model_entry = ttk.Entry(model_frame)  # 输入框
        model_entry.insert(0, vehicle.model or "")  # 插入值
        model_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 颜色
        color_frame = ttk.Frame(edit_frame)  # 颜色框架
        color_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        color_label = ttk.Label(color_frame, text="颜色:", width=10)  # 标签
        color_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        color_entry = ttk.Entry(color_frame)  # 输入框
        color_entry.insert(0, vehicle.color or "")  # 插入值
        color_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 底部按钮
        button_frame = ttk.Frame(edit_frame)  # 按钮框架
        button_frame.pack(fill=tk.X, pady=20)  # 水平填充，垂直间距
        
        save_button = ttk.Button(button_frame, text="保存", command=lambda: self._save_vehicle_edit(edit_window, vehicle_id, type_var.get(), brand_entry.get(), model_entry.get(), color_entry.get()))  # 保存按钮
        save_button.pack(side=tk.RIGHT, padx=5)  # 右侧，水平间距
        
        cancel_button = ttk.Button(button_frame, text="取消", command=edit_window.destroy)  # 取消按钮
        cancel_button.pack(side=tk.RIGHT, padx=5)  # 右侧，水平间距
    
    def _save_vehicle_edit(self, window, vehicle_id, vehicle_type, brand, model, color):
        """
        保存车辆编辑
        
        将编辑后的车辆信息保存到数据库。
        """
        # 保存车辆编辑
        try:
            self.parking_system.vehicle_manager.update_vehicle(
                vehicle_id,
                vehicle_type=vehicle_type,
                brand=brand,
                model=model,
                color=color
            )  # 调用车辆管理器更新
            messagebox.showinfo("成功", "车辆信息更新成功")  # 成功提示
            window.destroy()  # 关闭窗口
            self._refresh_vehicle_table()  # 刷新表格
        except Exception as e:
            messagebox.showerror("错误", f"更新失败: {e}")  # 错误提示
    
    def _delete_vehicle(self):
        """
        删除车辆
        
        从数据库中删除选中的车辆。
        """
        # 删除车辆
        selected_items = self.vehicle_tree.selection()  # 获取选中的行
        if not selected_items:
            messagebox.showwarning("警告", "请选择一辆车")  # 提示选择车辆
            return
        
        item = selected_items[0]  # 获取第一行
        values = self.vehicle_tree.item(item, "values")  # 获取行数据
        vehicle_id = values[0]  # 获取车辆ID
        plate_number = values[1]  # 获取车牌号码
        
        # 确认删除
        if messagebox.askyesno("确认", f"确定要删除车辆 {plate_number} 吗？"):  # 确认对话框
            try:
                self.parking_system.vehicle_manager.delete_vehicle(vehicle_id)  # 调用车辆管理器删除
                messagebox.showinfo("成功", "车辆删除成功")  # 成功提示
                self._refresh_vehicle_table()  # 刷新表格
            except Exception as e:
                messagebox.showerror("错误", f"删除失败: {e}")  # 错误提示
    
    def _show_vehicle_entry_window(self):
        """
        显示车辆进场窗口
        
        创建并显示车辆进场登记窗口。
        """
        # 显示车辆进场窗口
        entry_window = tk.Toplevel(self.root)  # 创建窗口
        entry_window.title("车辆进场")  # 设置标题
        entry_window.geometry("400x200")  # 设置大小
        
        # 创建进场表单
        entry_frame = ttk.Frame(entry_window, padding="20")  # 表单框架
        entry_frame.pack(fill=tk.BOTH, expand=True)  # 填充窗口
        
        # 车牌号码
        plate_frame = ttk.Frame(entry_frame)  # 车牌号码框架
        plate_frame.pack(fill=tk.X, pady=10)  # 水平填充，垂直间距
        
        plate_label = ttk.Label(plate_frame, text="车牌号码:", width=10)  # 标签
        plate_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        plate_entry = ttk.Entry(plate_frame)  # 输入框
        plate_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        plate_entry.focus()  # 设置焦点
        
        # 底部按钮
        button_frame = ttk.Frame(entry_frame)  # 按钮框架
        button_frame.pack(fill=tk.X, pady=20)  # 水平填充，垂直间距
        
        confirm_button = ttk.Button(button_frame, text="确认进场", command=lambda: self._handle_vehicle_entry(entry_window, plate_entry.get()))  # 确认按钮
        confirm_button.pack(side=tk.RIGHT, padx=5)  # 右侧，水平间距
        
        cancel_button = ttk.Button(button_frame, text="取消", command=entry_window.destroy)  # 取消按钮
        cancel_button.pack(side=tk.RIGHT, padx=5)  # 右侧，水平间距
    
    def _handle_vehicle_entry(self, window, plate_number):
        """
        处理车辆进场
        
        处理车辆进场请求，分配车位，记录进场信息。
        """
        # 处理车辆进场
        plate_number = plate_number.strip()  # 去除空格
        if not plate_number:
            messagebox.showwarning("警告", "请输入车牌号码")  # 提示输入
            return
        
        try:
            # 分配车位
            space_id = self.parking_system.space_manager.allocation_algorithm.allocate_space("小型车")  # 调用分配算法分配车位
            if not space_id:
                messagebox.showerror("错误", "没有可用车位")  # 无车位提示
                return
            
            # 记录车辆进场
            self.parking_system.vehicle_manager.record_entry(plate_number, space_id)  # 调用车辆管理器记录进场
            
            # 更新车位状态
            self.parking_system.space_manager.occupy_space(space_id)  # 调用空间管理器占用车位
            
            messagebox.showinfo("成功", f"车辆 {plate_number} 进场成功，分配车位 ID: {space_id}")  # 成功提示
            window.destroy()  # 关闭窗口
            
            # 刷新车辆表格和车位表格
            self._refresh_vehicle_table()  # 刷新车辆表格
            self._refresh_parking_space_table()  # 刷新车位表格
            
        except Exception as e:
            messagebox.showerror("错误", f"车辆进场失败: {e}")  # 错误提示
    
    def _show_vehicle_exit_window(self):
        """
        显示车辆出场窗口
        
        创建并显示车辆出场登记窗口。
        """
        # 显示车辆出场窗口
        exit_window = tk.Toplevel(self.root)  # 创建窗口
        exit_window.title("车辆出场")  # 设置标题
        exit_window.geometry("400x200")  # 设置大小
        
        # 创建出场表单
        exit_frame = ttk.Frame(exit_window, padding="20")  # 表单框架
        exit_frame.pack(fill=tk.BOTH, expand=True)  # 填充窗口
        
        # 车牌号码
        plate_frame = ttk.Frame(exit_frame)  # 车牌号码框架
        plate_frame.pack(fill=tk.X, pady=10)  # 水平填充，垂直间距
        
        plate_label = ttk.Label(plate_frame, text="车牌号码:", width=10)  # 标签
        plate_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        plate_entry = ttk.Entry(plate_frame)  # 输入框
        plate_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        plate_entry.focus()  # 设置焦点
        
        # 底部按钮
        button_frame = ttk.Frame(exit_frame)  # 按钮框架
        button_frame.pack(fill=tk.X, pady=20)  # 水平填充，垂直间距
        
        confirm_button = ttk.Button(button_frame, text="确认出场", command=lambda: self._handle_vehicle_exit(exit_window, plate_entry.get()))  # 确认按钮
        confirm_button.pack(side=tk.RIGHT, padx=5)  # 右侧，水平间距
        
        cancel_button = ttk.Button(button_frame, text="取消", command=exit_window.destroy)  # 取消按钮
        cancel_button.pack(side=tk.RIGHT, padx=5)  # 右侧，水平间距
    
    def _handle_vehicle_exit(self, window, plate_number):
        """
        处理车辆出场
        
        处理车辆出场请求，计算费用，记录出场信息，释放车位。
        """
        # 处理车辆出场
        plate_number = plate_number.strip()  # 去除空格
        if not plate_number:
            messagebox.showwarning("警告", "请输入车牌号码")  # 提示输入
            return
        
        try:
            # 记录车辆出场
            record_id = self.parking_system.vehicle_manager.record_exit(plate_number)  # 调用车辆管理器记录出场
            
            # 获取车辆信息
            vehicle = self.parking_system.vehicle_manager.get_vehicle_by_plate(plate_number)  # 获取车辆信息
            
            # 处理支付
            payment_result = self.parking_system.fee_manager.process_exit_payment(plate_number, "cash")  # 调用费用管理器处理支付
            
            # 释放车位
            self.parking_system.space_manager.release_space(vehicle.parking_space_id)  # 调用空间管理器释放车位
            
            messagebox.showinfo("成功", f"车辆 {plate_number} 出场成功，费用: {payment_result['fee']}元")  # 成功提示
            window.destroy()  # 关闭窗口
            
            # 刷新车辆表格和车位表格
            self._refresh_vehicle_table()  # 刷新车辆表格
            self._refresh_parking_space_table()  # 刷新车位表格
            
        except Exception as e:
            messagebox.showerror("错误", f"车辆出场失败: {e}")  # 错误提示
    
    def _show_vehicle_register_window(self):
        """
        显示车辆注册窗口
        
        创建并显示车辆注册窗口，用于新车辆登记。
        """
        # 显示车辆注册窗口
        register_window = tk.Toplevel(self.root)  # 创建窗口
        register_window.title("车辆注册")  # 设置标题
        register_window.geometry("400x300")  # 设置大小
        
        # 创建注册表单
        register_frame = ttk.Frame(register_window, padding="20")  # 表单框架
        register_frame.pack(fill=tk.BOTH, expand=True)  # 填充窗口
        
        # 车牌号码
        plate_frame = ttk.Frame(register_frame)  # 车牌号码框架
        plate_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        plate_label = ttk.Label(plate_frame, text="车牌号码:", width=10)  # 标签
        plate_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        plate_entry = ttk.Entry(plate_frame)  # 输入框
        plate_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        plate_entry.focus()  # 设置焦点
        
        # 车辆类型
        type_frame = ttk.Frame(register_frame)  # 车辆类型框架
        type_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        type_label = ttk.Label(type_frame, text="车辆类型:", width=10)  # 标签
        type_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        type_var = tk.StringVar(value="小型车")  # 变量
        type_combo = ttk.Combobox(type_frame, textvariable=type_var, values=["小型车", "大型车", "新能源汽车"])  # 下拉框
        type_combo.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 品牌
        brand_frame = ttk.Frame(register_frame)  # 品牌框架
        brand_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        brand_label = ttk.Label(brand_frame, text="品牌:", width=10)  # 标签
        brand_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        brand_entry = ttk.Entry(brand_frame)  # 输入框
        brand_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 型号
        model_frame = ttk.Frame(register_frame)  # 型号框架
        model_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        model_label = ttk.Label(model_frame, text="型号:", width=10)  # 标签
        model_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        model_entry = ttk.Entry(model_frame)  # 输入框
        model_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 颜色
        color_frame = ttk.Frame(register_frame)  # 颜色框架
        color_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        color_label = ttk.Label(color_frame, text="颜色:", width=10)  # 标签
        color_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        color_entry = ttk.Entry(color_frame)  # 输入框
        color_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 底部按钮
        button_frame = ttk.Frame(register_frame)  # 按钮框架
        button_frame.pack(fill=tk.X, pady=20)  # 水平填充，垂直间距
        
        register_button = ttk.Button(button_frame, text="注册", command=lambda: self._handle_vehicle_register(register_window, plate_entry.get(), type_var.get(), brand_entry.get(), model_entry.get(), color_entry.get()))  # 注册按钮
        register_button.pack(side=tk.RIGHT, padx=5)  # 右侧，水平间距
        
        cancel_button = ttk.Button(button_frame, text="取消", command=register_window.destroy)  # 取消按钮
        cancel_button.pack(side=tk.RIGHT, padx=5)  # 右侧，水平间距
    
    def _handle_vehicle_register(self, window, plate_number, vehicle_type, brand, model, color):
        """
        处理车辆注册
        
        将新车辆信息注册到数据库。
        """
        # 处理车辆注册
        plate_number = plate_number.strip()  # 去除空格
        if not plate_number:
            messagebox.showwarning("警告", "请输入车牌号码")  # 提示输入
            return
        
        try:
            # 注册车辆
            self.parking_system.vehicle_manager.register_vehicle(plate_number, vehicle_type, brand, model, color)  # 调用车辆管理器注册
            
            messagebox.showinfo("成功", f"车辆 {plate_number} 注册成功")  # 成功提示
            window.destroy()  # 关闭窗口
            
            # 刷新车辆表格
            self._refresh_vehicle_table()  # 刷新车辆表格
            
        except Exception as e:
            messagebox.showerror("错误", f"车辆注册失败: {e}")  # 错误提示
    
    def _create_parking_space_tab(self):
        """
        创建车位管理标签页
        
        创建车位管理功能的标签页，包括车位分配、释放、添加、编辑、删除等功能。
        """
        # 创建车位管理标签页
        space_frame = ttk.Frame(self.notebook)  # 车位管理框架
        self.notebook.add(space_frame, text="车位管理")  # 添加到标签页控件
        
        # 顶部工具栏
        toolbar = ttk.Frame(space_frame)  # 工具栏框架
        toolbar.pack(fill=tk.X, padx=5, pady=5)  # 水平填充，边距
        
        # 添加车位按钮
        add_button = ttk.Button(toolbar, text="添加车位", command=self._show_add_parking_space_window)  # 添加车位按钮
        add_button.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        # 刷新按钮
        refresh_button = ttk.Button(toolbar, text="刷新", command=self._refresh_parking_space_table)  # 刷新按钮
        refresh_button.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        # 搜索框
        search_frame = ttk.Frame(toolbar)  # 搜索框框架
        search_frame.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=5)  # 右侧，水平填充
        
        search_label = ttk.Label(search_frame, text="搜索:")  # 搜索标签
        search_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        self.space_search_var = tk.StringVar()  # 搜索文本变量
        search_entry = ttk.Entry(search_frame, textvariable=self.space_search_var)  # 搜索输入框
        search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 左侧，水平填充
        
        search_button = ttk.Button(search_frame, text="搜索", command=self._search_parking_spaces)  # 搜索按钮
        search_button.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        # 表格框架
        table_frame = ttk.Frame(space_frame)  # 表格框架
        table_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)  # 填充整个标签页
        
        # 创建表格
        columns = ("id", "车位号", "楼层", "车位类型", "状态", "是否预订", "预订用户ID")  # 列名
        self.space_tree = ttk.Treeview(table_frame, columns=columns, show="headings")  # 创建树状表格
        
        # 设置列宽
        for col in columns:
            self.space_tree.heading(col, text=col)  # 设置列标题
            self.space_tree.column(col, width=100)  # 设置列宽
        
        # 设置垂直滚动条
        scrollbar_y = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.space_tree.yview)
        self.space_tree.configure(yscroll=scrollbar_y.set)  # 绑定滚动条
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)  # 右侧，垂直填充
        
        # 设置水平滚动条
        scrollbar_x = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.space_tree.xview)
        self.space_tree.configure(xscroll=scrollbar_x.set)  # 绑定滚动条
        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)  # 底部，水平填充
        
        self.space_tree.pack(fill=tk.BOTH, expand=True)  # 填充整个表格框架
        
        # 右键菜单
        self.space_tree.bind("<Button-3>", self._show_space_context_menu)  # 绑定右键菜单事件
        self.space_context_menu = tk.Menu(self.space_tree, tearoff=0)  # 创建右键菜单
        self.space_context_menu.add_command(label="查看详情", command=self._show_space_detail)  # 查看详情菜单项
        self.space_context_menu.add_command(label="编辑车位", command=self._edit_space)  # 编辑车位菜单项
        self.space_context_menu.add_command(label="删除车位", command=self._delete_space)  # 删除车位菜单项
        self.space_context_menu.add_separator()  # 分隔线
        self.space_context_menu.add_command(label="释放车位", command=self._release_space)  # 释放车位菜单项
    
    def _refresh_parking_space_table(self):
        """
        刷新车位表格
        
        从数据库获取最新车位数据，更新表格显示。
        """
        # 刷新车位表格
        # 清空表格
        for item in self.space_tree.get_children():
            self.space_tree.delete(item)  # 删除所有行
        
        # 获取所有车位
        spaces = self.parking_system.space_manager.get_all_spaces()  # 调用空间管理器获取数据
        
        # 插入数据
        for space in spaces:
            self.space_tree.insert("", tk.END, values=(
                space.id,
                space.space_number,
                space.floor,
                space.space_type,
                space.status,
                "是" if space.is_reserved else "否",  # 转换为中文显示
                space.reserved_user_id or ""
            ))  # 插入一行数据
    
    def _search_parking_spaces(self):
        """
        搜索车位
        
        根据搜索条件过滤车位数据，更新表格显示。
        """
        # 搜索车位
        search_text = self.space_search_var.get().strip()  # 获取搜索文本
        if not search_text:
            self._refresh_parking_space_table()  # 空搜索，刷新全部
            return
        
        # 清空表格
        for item in self.space_tree.get_children():
            self.space_tree.delete(item)  # 删除所有行
        
        # 获取所有车位
        spaces = self.parking_system.space_manager.get_all_spaces()  # 获取所有车位
        
        # 过滤车位
        filtered_spaces = []
        for space in spaces:
            if search_text in str(space.space_number) or search_text in str(space.space_type) or search_text in str(space.floor):
                filtered_spaces.append(space)  # 添加匹配的车位
        
        # 插入数据
        for space in filtered_spaces:
            self.space_tree.insert("", tk.END, values=(
                space.id,
                space.space_number,
                space.floor,
                space.space_type,
                space.status,
                "是" if space.is_reserved else "否",  # 转换为中文显示
                space.reserved_user_id or ""
            ))  # 插入匹配的车位
    
    def _show_space_context_menu(self, event):
        """
        显示车位右键菜单
        
        在鼠标右键点击表格时，显示车位操作的右键菜单。
        """
        # 显示车位右键菜单
        item = self.space_tree.identify_row(event.y)  # 获取点击的行
        if item:
            self.space_tree.selection_set(item)  # 选中该行
            self.space_context_menu.post(event.x_root, event.y_root)  # 显示右键菜单
    
    def _show_space_detail(self):
        """
        查看车位详情
        
        显示选中车位的详细信息。
        """
        # 查看车位详情
        selected_items = self.space_tree.selection()  # 获取选中的行
        if not selected_items:
            messagebox.showwarning("警告", "请选择一个车位")  # 提示选择车位
            return
        
        item = selected_items[0]  # 获取第一行
        values = self.space_tree.item(item, "values")  # 获取行数据
        space_id = values[0]  # 获取车位ID
        
        # 获取车位详情
        space = self.parking_system.space_manager.get_space_by_id(space_id)  # 调用空间管理器获取详情
        
        # 显示详情窗口
        detail_window = tk.Toplevel(self.root)  # 创建详情窗口
        detail_window.title(f"车位详情 - {space.space_number}")  # 设置窗口标题
        detail_window.geometry("400x300")  # 设置窗口大小
        
        # 创建详情表单
        detail_frame = ttk.Frame(detail_window, padding="20")  # 详情表单框架
        detail_frame.pack(fill=tk.BOTH, expand=True)  # 填充窗口
        
        # 显示车位信息
        info_text = f"ID: {space.id}\n"
        info_text += f"车位号: {space.space_number}\n"
        info_text += f"楼层: {space.floor}\n"
        info_text += f"车位类型: {space.space_type}\n"
        info_text += f"状态: {space.status}\n"
        info_text += f"是否预订: {'是' if space.is_reserved else '否'}\n"
        info_text += f"预订用户ID: {space.reserved_user_id or '无'}\n"
        info_text += f"创建时间: {space.created_at}\n"
        info_text += f"更新时间: {space.updated_at}\n"
        
        info_label = ttk.Label(detail_frame, text=info_text, justify=tk.LEFT)  # 显示信息
        info_label.pack(fill=tk.BOTH, expand=True)  # 填充表单
    
    def _edit_space(self):
        """
        编辑车位信息
        
        显示车位信息编辑窗口，允许修改车位的基本信息。
        """
        # 编辑车位信息
        selected_items = self.space_tree.selection()  # 获取选中的行
        if not selected_items:
            messagebox.showwarning("警告", "请选择一个车位")  # 提示选择车位
            return
        
        item = selected_items[0]  # 获取第一行
        values = self.space_tree.item(item, "values")  # 获取行数据
        space_id = values[0]  # 获取车位ID
        
        # 获取车位详情
        space = self.parking_system.space_manager.get_space_by_id(space_id)  # 获取车位详情
        
        # 显示编辑窗口
        edit_window = tk.Toplevel(self.root)  # 创建编辑窗口
        edit_window.title(f"编辑车位 - {space.space_number}")  # 设置窗口标题
        edit_window.geometry("400x300")  # 设置窗口大小
        
        # 创建编辑表单
        edit_frame = ttk.Frame(edit_window, padding="20")  # 编辑表单框架
        edit_frame.pack(fill=tk.BOTH, expand=True)  # 填充窗口
        
        # 车位号
        number_frame = ttk.Frame(edit_frame)  # 车位号框架
        number_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        number_label = ttk.Label(number_frame, text="车位号:", width=10)  # 标签
        number_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        number_entry = ttk.Entry(edit_frame)  # 输入框
        number_entry.insert(0, space.space_number)  # 插入值
        number_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 楼层
        floor_frame = ttk.Frame(edit_frame)  # 楼层框架
        floor_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        floor_label = ttk.Label(floor_frame, text="楼层:", width=10)  # 标签
        floor_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        floor_entry = ttk.Entry(edit_frame)  # 输入框
        floor_entry.insert(0, space.floor)  # 插入值
        floor_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 车位类型
        type_frame = ttk.Frame(edit_frame)  # 车位类型框架
        type_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        type_label = ttk.Label(type_frame, text="车位类型:", width=10)  # 标签
        type_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        type_var = tk.StringVar(value=space.space_type)  # 变量
        type_combo = ttk.Combobox(edit_frame, textvariable=type_var, values=["小型车", "大型车", "新能源汽车"])  # 下拉框
        type_combo.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 状态
        status_frame = ttk.Frame(edit_frame)  # 状态框架
        status_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        status_label = ttk.Label(status_frame, text="状态:", width=10)  # 标签
        status_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        status_var = tk.StringVar(value=space.status)  # 变量
        status_combo = ttk.Combobox(edit_frame, textvariable=status_var, values=["available", "occupied", "reserved"])  # 下拉框
        status_combo.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 底部按钮
        button_frame = ttk.Frame(edit_frame)  # 按钮框架
        button_frame.pack(fill=tk.X, pady=20)  # 水平填充，垂直间距
        
        save_button = ttk.Button(button_frame, text="保存", command=lambda: self._save_space_edit(edit_window, space_id, number_entry.get(), floor_entry.get(), type_var.get(), status_var.get()))  # 保存按钮
        save_button.pack(side=tk.RIGHT, padx=5)  # 右侧，水平间距
        
        cancel_button = ttk.Button(button_frame, text="取消", command=edit_window.destroy)  # 取消按钮
        cancel_button.pack(side=tk.RIGHT, padx=5)  # 右侧，水平间距
    
    def _save_space_edit(self, window, space_id, space_number, floor, space_type, status):
        """
        保存车位编辑
        
        将编辑后的车位信息保存到数据库。
        """
        # 保存车位编辑
        try:
            self.parking_system.space_manager.update_vehicle(
                space_id,
                space_number=space_number,
                floor=int(floor),
                space_type=space_type,
                status=status
            )  # 调用空间管理器更新
            messagebox.showinfo("成功", "车位信息更新成功")  # 成功提示
            window.destroy()  # 关闭窗口
            self._refresh_parking_space_table()  # 刷新车位表格
        except Exception as e:
            messagebox.showerror("错误", f"更新失败: {e}")  # 错误提示
    
    def _delete_space(self):
        """
        删除车位
        
        从数据库中删除选中的车位。
        """
        # 删除车位
        selected_items = self.space_tree.selection()  # 获取选中的行
        if not selected_items:
            messagebox.showwarning("警告", "请选择一个车位")  # 提示选择车位
            return
        
        item = selected_items[0]  # 获取第一行
        values = self.space_tree.item(item, "values")  # 获取行数据
        space_id = values[0]  # 获取车位ID
        space_number = values[1]  # 获取车位号
        
        # 确认删除
        if messagebox.askyesno("确认", f"确定要删除车位 {space_number} 吗？"):  # 确认对话框
            try:
                self.parking_system.space_manager.delete_space(space_id)  # 调用空间管理器删除
                messagebox.showinfo("成功", "车位删除成功")  # 成功提示
                self._refresh_parking_space_table()  # 刷新车位表格
            except Exception as e:
                messagebox.showerror("错误", f"删除失败: {e}")  # 错误提示
    
    def _release_space(self):
        """
        释放车位
        
        将选中的车位状态从占用或预订状态释放为可用状态。
        """
        # 释放车位
        selected_items = self.space_tree.selection()  # 获取选中的行
        if not selected_items:
            messagebox.showwarning("警告", "请选择一个车位")  # 提示选择车位
            return
        
        item = selected_items[0]  # 获取第一行
        values = self.space_tree.item(item, "values")  # 获取行数据
        space_id = values[0]  # 获取车位ID
        space_number = values[1]  # 获取车位号
        
        # 确认释放
        if messagebox.askyesno("确认", f"确定要释放车位 {space_number} 吗？"):  # 确认对话框
            try:
                self.parking_system.space_manager.release_space(space_id)  # 调用空间管理器释放
                messagebox.showinfo("成功", "车位释放成功")  # 成功提示
                self._refresh_parking_space_table()  # 刷新车位表格
            except Exception as e:
                messagebox.showerror("错误", f"释放失败: {e}")  # 错误提示
    
    def _show_add_parking_space_window(self):
        """
        显示添加车位窗口
        
        创建并显示添加车位的窗口，用于新增车位。
        """
        # 显示添加车位窗口
        add_window = tk.Toplevel(self.root)  # 创建窗口
        add_window.title("添加车位")  # 设置标题
        add_window.geometry("400x300")  # 设置大小
        
        # 创建添加表单
        add_frame = ttk.Frame(add_window, padding="20")  # 表单框架
        add_frame.pack(fill=tk.BOTH, expand=True)  # 填充窗口
        
        # 车位号
        number_frame = ttk.Frame(add_frame)  # 车位号框架
        number_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        number_label = ttk.Label(number_frame, text="车位号:", width=10)  # 标签
        number_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        number_entry = ttk.Entry(number_frame)  # 输入框
        number_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        number_entry.focus()  # 设置焦点
        
        # 楼层
        floor_frame = ttk.Frame(add_frame)  # 楼层框架
        floor_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        floor_label = ttk.Label(floor_frame, text="楼层:", width=10)  # 标签
        floor_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        floor_entry = ttk.Entry(floor_frame)  # 输入框
        floor_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 车位类型
        type_frame = ttk.Frame(add_frame)  # 车位类型框架
        type_frame.pack(fill=tk.X, pady=5)  # 水平填充，垂直间距
        
        type_label = ttk.Label(type_frame, text="车位类型:", width=10)  # 标签
        type_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        type_var = tk.StringVar(value="小型车")  # 变量
        type_combo = ttk.Combobox(type_frame, textvariable=type_var, values=["小型车", "大型车", "新能源汽车"])  # 下拉框
        type_combo.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)  # 水平填充
        
        # 底部按钮
        button_frame = ttk.Frame(add_frame)  # 按钮框架
        button_frame.pack(fill=tk.X, pady=20)  # 水平填充，垂直间距
        
        add_button = ttk.Button(button_frame, text="添加", command=lambda: self._handle_add_parking_space(add_window, number_entry.get(), floor_entry.get(), type_var.get()))  # 添加按钮
        add_button.pack(side=tk.RIGHT, padx=5)  # 右侧，水平间距
        
        cancel_button = ttk.Button(button_frame, text="取消", command=add_window.destroy)  # 取消按钮
        cancel_button.pack(side=tk.RIGHT, padx=5)  # 右侧，水平间距
    
    def _handle_add_parking_space(self, window, space_number, floor, space_type):
        """
        处理添加车位
        
        将新车位信息添加到数据库。
        """
        # 处理添加车位
        space_number = space_number.strip()  # 去除空格
        floor = floor.strip()  # 去除空格
        
        if not space_number or not floor:
            messagebox.showwarning("警告", "请输入车位号和楼层")  # 提示输入
            return
        
        try:
            floor = int(floor)  # 转换为整数
            
            # 添加车位
            self.parking_system.space_manager.add_space(space_number, floor, space_type)  # 调用空间管理器添加
            
            messagebox.showinfo("成功", f"车位 {space_number} 添加成功")  # 成功提示
            window.destroy()  # 关闭窗口
            
            # 刷新车位表格
            self._refresh_parking_space_table()  # 刷新车位表格
            
        except ValueError as e:
            messagebox.showerror("错误", f"无效的输入: {e}")  # 无效输入提示
        except Exception as e:
            messagebox.showerror("错误", f"添加车位失败: {e}")  # 错误提示
    
    def _create_user_management_tab(self):
        """
        创建用户管理标签页
        
        创建用户管理功能的标签页，包括用户添加、编辑、删除、会员管理等功能。
        """
        # 创建用户管理标签页
        user_frame = ttk.Frame(self.notebook)  # 用户管理框架
        self.notebook.add(user_frame, text="用户管理")  # 添加到标签页控件
        
        # 顶部工具栏
        toolbar = ttk.Frame(user_frame)  # 工具栏框架
        toolbar.pack(fill=tk.X, padx=5, pady=5)  # 水平填充，边距
        
        # 添加用户按钮
        add_button = ttk.Button(toolbar, text="添加用户", command=self._show_add_user_window)  # 添加用户按钮
        add_button.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        # 刷新按钮
        refresh_button = ttk.Button(toolbar, text="刷新", command=self._refresh_user_table)  # 刷新按钮
        refresh_button.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        # 搜索框
        search_frame = ttk.Frame(toolbar)  # 搜索框框架
        search_frame.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=5)  # 右侧，水平填充
        
        search_label = ttk.Label(search_frame, text="搜索:")  # 搜索标签
        search_label.pack(side=tk.LEFT, padx=5)  # 左侧，水平间距
        
        self.user_search_var = tk.StringVar()  # 搜索文本变量
        search_entry = ttk.Entry(search_frame