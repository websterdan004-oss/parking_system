#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据库管理模块

该模块负责智能停车场管理系统的数据库连接、表创建和基本操作，
使用SQLite数据库存储所有系统数据。
"""

import sqlite3
import logging
import json
from datetime import datetime

logger = logging.getLogger(__name__)  # 创建当前模块的日志记录器

class Database:
    """
    数据库管理类
    
    负责数据库连接的建立与关闭，提供基本的SQL执行方法，
    以及系统所需的所有数据库表的创建。
    """
    
    def __init__(self, db_path='parking_system.db'):
        """
        初始化数据库连接对象
        
        Args:
            db_path (str): SQLite数据库文件路径，默认为parking_system.db
        """
        self.db_path = db_path  # 数据库文件路径
        self.conn = None  # 数据库连接对象
        self.cursor = None  # 数据库游标对象
    
    def connect(self):
        """
        建立数据库连接
        
        创建SQLite数据库连接，设置行工厂，获取游标，
        并调用_create_tables方法创建所有必要的数据库表。
        
        Raises:
            Exception: 当数据库连接失败时抛出异常
        """
        logger.info(f"连接到数据库: {self.db_path}")
        try:
            # 建立数据库连接，允许跨线程访问
            self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
            # 设置行工厂为sqlite3.Row，使查询结果可以通过列名访问
            self.conn.row_factory = sqlite3.Row
            # 获取游标对象
            self.cursor = self.conn.cursor()
            # 创建所有必要的数据库表
            self._create_tables()
            logger.info("数据库连接成功")
        except Exception as e:
            logger.error(f"数据库连接失败: {e}")
            raise
    
    def disconnect(self):
        """
        关闭数据库连接
        
        关闭当前的数据库连接，并将连接和游标对象设为None。
        """
        logger.info("关闭数据库连接")
        if self.conn:
            self.conn.close()
            self.conn = None
            self.cursor = None
    
    def _create_tables(self):
        """
        创建数据库表
        
        创建系统所需的所有数据库表，包括：
        - vehicles: 车辆信息表
        - parking_spaces: 车位信息表
        - users: 用户信息表
        - parking_records: 停车记录表
        - fee_rules: 收费规则表
        - system_configs: 系统配置表
        - logs: 日志记录表
        - member_levels: 会员等级表
        - reservations: 车位预订表
        - payments: 支付记录表
        - devices: 设备信息表
        - statistics: 报表统计表
        """
        logger.info("创建数据库表")
        
        # 车辆信息表 - 存储所有进出停车场的车辆信息
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS vehicles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- 车辆ID，主键自增
                plate_number TEXT UNIQUE NOT NULL,  -- 车牌号，唯一且非空
                vehicle_type TEXT NOT NULL,  -- 车辆类型（小型车、大型车等）
                brand TEXT,  -- 车辆品牌
                model TEXT,  -- 车辆型号
                color TEXT,  -- 车辆颜色
                entry_time DATETIME,  -- 入场时间
                exit_time DATETIME,  -- 出场时间
                parking_space_id INTEGER,  -- 停放的车位ID
                status TEXT NOT NULL,  -- 车辆状态（在场、离场等）
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 创建时间
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP  -- 更新时间
            )
        ''')
        
        # 车位信息表 - 存储所有停车位的信息
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS parking_spaces (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- 车位ID，主键自增
                space_number TEXT UNIQUE NOT NULL,  -- 车位编号，唯一且非空
                floor INTEGER NOT NULL,  -- 所在楼层
                space_type TEXT NOT NULL,  -- 车位类型（普通车位、VIP车位等）
                status TEXT NOT NULL,  -- 车位状态（空闲、占用、维修等）
                is_reserved BOOLEAN DEFAULT FALSE,  -- 是否被预订
                reserved_user_id INTEGER,  -- 预订用户ID
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 创建时间
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP  -- 更新时间
            )
        ''')
        
        # 用户信息表 - 存储系统用户和会员信息
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- 用户ID，主键自增
                username TEXT UNIQUE NOT NULL,  -- 用户名，唯一且非空
                password TEXT NOT NULL,  -- 密码（加密存储）
                role TEXT NOT NULL,  -- 角色（管理员、普通用户等）
                real_name TEXT,  -- 真实姓名
                phone TEXT,  -- 手机号码
                email TEXT,  -- 电子邮箱
                vehicle_plate TEXT,  -- 关联的车牌号
                is_member BOOLEAN DEFAULT FALSE,  -- 是否为会员
                member_level TEXT,  -- 会员等级
                member_expiry DATETIME,  -- 会员到期时间
                balance REAL DEFAULT 0.0,  -- 账户余额
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 创建时间
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP  -- 更新时间
            )
        ''')
        
        # 停车记录表 - 存储每辆车的停车记录
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS parking_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- 记录ID，主键自增
                vehicle_id INTEGER NOT NULL,  -- 车辆ID，外键关联vehicles表
                user_id INTEGER,  -- 用户ID，外键关联users表
                parking_space_id INTEGER NOT NULL,  -- 车位ID，外键关联parking_spaces表
                entry_time DATETIME NOT NULL,  -- 入场时间
                exit_time DATETIME,  -- 出场时间
                duration INTEGER,  -- 停车时长（分钟）
                fee REAL,  -- 停车费用
                payment_status TEXT,  -- 支付状态（未支付、已支付等）
                payment_method TEXT,  -- 支付方式
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 创建时间
                FOREIGN KEY (vehicle_id) REFERENCES vehicles(id),
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (parking_space_id) REFERENCES parking_spaces(id)
            )
        ''')
        
        # 收费规则表 - 存储不同车辆类型的收费规则
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS fee_rules (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- 规则ID，主键自增
                rule_name TEXT NOT NULL,  -- 规则名称
                vehicle_type TEXT NOT NULL,  -- 适用车辆类型
                time_unit TEXT NOT NULL,  -- 计时单位（小时、分钟等）
                unit_price REAL NOT NULL,  -- 单位价格
                free_duration INTEGER DEFAULT 0,  -- 免费时长（分钟）
                max_daily_fee REAL,  -- 每日最高收费
                is_active BOOLEAN DEFAULT TRUE,  -- 是否启用
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 创建时间
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP  -- 更新时间
            )
        ''')
        
        # 系统配置表 - 存储系统的各种配置参数
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS system_configs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- 配置ID，主键自增
                config_key TEXT UNIQUE NOT NULL,  -- 配置键，唯一且非空
                config_value TEXT NOT NULL,  -- 配置值
                description TEXT,  -- 配置描述
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 创建时间
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP  -- 更新时间
            )
        ''')
        
        # 日志记录表 - 存储系统操作日志
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- 日志ID，主键自增
                log_time DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 日志时间
                log_level TEXT NOT NULL,  -- 日志级别（INFO、ERROR等）
                module TEXT NOT NULL,  -- 日志来源模块
                message TEXT NOT NULL,  -- 日志消息
                details TEXT  -- 日志详细信息
            )
        ''')
        
        # 会员等级表 - 存储不同会员等级的信息
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS member_levels (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- 等级ID，主键自增
                level_name TEXT UNIQUE NOT NULL,  -- 等级名称，唯一且非空
                discount_rate REAL NOT NULL,  -- 折扣率
                monthly_fee REAL NOT NULL,  -- 月费
                benefits TEXT,  -- 会员权益
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 创建时间
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP  -- 更新时间
            )
        ''')
        
        # 车位预订表 - 存储车位预订信息
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS reservations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- 预订ID，主键自增
                user_id INTEGER NOT NULL,  -- 用户ID，外键关联users表
                parking_space_id INTEGER NOT NULL,  -- 车位ID，外键关联parking_spaces表
                vehicle_plate TEXT NOT NULL,  -- 预订车辆的车牌号
                reservation_time DATETIME NOT NULL,  -- 预订时间
                start_time DATETIME NOT NULL,  -- 预订开始时间
                end_time DATETIME NOT NULL,  -- 预订结束时间
                status TEXT NOT NULL,  -- 预订状态（有效、已取消、已过期等）
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 创建时间
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (parking_space_id) REFERENCES parking_spaces(id)
            )
        ''')
        
        # 支付记录表 - 存储停车费用的支付记录
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- 支付ID，主键自增
                record_id INTEGER NOT NULL,  -- 停车记录ID，外键关联parking_records表
                amount REAL NOT NULL,  -- 支付金额
                payment_method TEXT NOT NULL,  -- 支付方式
                transaction_id TEXT UNIQUE,  -- 交易ID，唯一
                payment_time DATETIME,  -- 支付时间
                status TEXT NOT NULL,  -- 支付状态（成功、失败、处理中等）
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 创建时间
                FOREIGN KEY (record_id) REFERENCES parking_records(id)
            )
        ''')
        
        # 设备信息表 - 存储系统相关设备信息
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS devices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- 设备ID，主键自增
                device_name TEXT NOT NULL,  -- 设备名称
                device_type TEXT NOT NULL,  -- 设备类型（摄像头、道闸等）
                ip_address TEXT,  -- IP地址
                port INTEGER,  -- 端口号
                status TEXT NOT NULL,  -- 设备状态（在线、离线等）
                last_online DATETIME,  -- 最后在线时间
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,  -- 创建时间
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP  -- 更新时间
            )
        ''')
        
        # 报表统计表 - 存储每日统计数据
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS statistics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- 统计ID，主键自增
                stat_date DATE NOT NULL,  -- 统计日期
                total_vehicles INTEGER,  -- 总车辆数
                total_entries INTEGER,  -- 总入场次数
                total_exits INTEGER,  -- 总出场次数
                total_fee REAL,  -- 总收费
                occupancy_rate REAL,  -- 车位占用率
                avg_stay_time INTEGER,  -- 平均停留时间（分钟）
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP  -- 创建时间
            )
        ''')
        
        # 提交所有表创建操作
        self.conn.commit()
        logger.info("数据库表创建完成")
    
    def execute(self, query, params=None):
        """
        执行SQL语句（INSERT、UPDATE、DELETE等）
        
        Args:
            query (str): SQL语句
            params (tuple, optional): SQL参数，默认为None
            
        Returns:
            int: 最后插入的行ID
            
        Raises:
            Exception: 当SQL执行失败时抛出异常
        """
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            # 提交事务
            self.conn.commit()
            # 返回最后插入的行ID
            return self.cursor.lastrowid
        except Exception as e:
            logger.error(f"SQL执行失败: {query} - {params} - {e}")
            # 回滚事务
            self.conn.rollback()
            raise
    
    def fetch_all(self, query, params=None):
        """
        执行查询语句，获取所有结果
        
        Args:
            query (str): SQL查询语句
            params (tuple, optional): SQL参数，默认为None
            
        Returns:
            list: 查询结果列表，每个元素是sqlite3.Row对象
            
        Raises:
            Exception: 当查询失败时抛出异常
        """
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            # 获取所有查询结果
            return self.cursor.fetchall()
        except Exception as e:
            logger.error(f"查询失败: {query} - {params} - {e}")
            raise
    
    def fetch_one(self, query, params=None):
        """
        执行查询语句，获取单个结果
        
        Args:
            query (str): SQL查询语句
            params (tuple, optional): SQL参数，默认为None
            
        Returns:
            sqlite3.Row: 查询结果，或None如果没有匹配的行
            
        Raises:
            Exception: 当查询失败时抛出异常
        """
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            # 获取单个查询结果
            return self.cursor.fetchone()
        except Exception as e:
            logger.error(f"查询失败: {query} - {params} - {e}")
            raise
    
    def get_connection(self):
        """
        获取数据库连接对象
        
        Returns:
            sqlite3.Connection: 数据库连接对象
        """
        return self.conn
    
    def get_cursor(self):
        """
        获取数据库游标对象
        
        Returns:
            sqlite3.Cursor: 数据库游标对象
        """
        return self.cursor