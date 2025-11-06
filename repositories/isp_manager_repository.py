from repositories.connections import get_isp_managerdb_connection

def get_user_by_userid(user_id):
    conn = get_isp_managerdb_connection()
    cur = conn.cursor()
    cur.execute("SELECT user_id, name, address FROM users WHERE user_id = %s", (user_id,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    if row:
        return {"user_id": row[0], "name": row[1], "address": row[2]}
    return None

def get_user_package_usage_by_userid(user_id):
    conn = get_isp_managerdb_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT usage_id, package_id, modem_id, month, total_quota, remaining_quota, last_updated
        FROM user_package_usage
        WHERE user_id = %s
        ORDER BY last_updated DESC LIMIT 1
    """, (user_id,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    if row:
        return dict(zip([
            "usage_id", "package_id", "modem_id", "month", "total_quota",
            "remaining_quota", "last_updated"
        ], row))
    return None

def get_modem_by_userid(user_id):
    conn = get_isp_managerdb_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT modem_id, status, last_restarted, uptime_days, 
               last_checked, connection_type, snr_margin, line_attenuation, 
               last_issue, maintenance_flag, location_id, alert_level
        FROM modems WHERE user_id = %s
    """, (user_id,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    if row:
        return dict(zip([
            "modem_id", "status", "last_restarted", "uptime_days",
            "last_checked", "connection_type", "snr_margin", "line_attenuation",
            "last_issue", "maintenance_flag", "location_id", "alert_level"
        ], row))
    return None


def get_infrastructure_events_by_userid(user_id: int):
    conn = get_isp_managerdb_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT event_id, modem_id, user_id, event_type, start_time, end_time, description, severity, resolved
        FROM infrastructure_events
        WHERE user_id = %s
    """, (user_id,))
    result = cur.fetchall()
    cur.close()
    conn.close()
    return result


def get_infrastructure_coverage(city: str, district: str):
    conn = get_isp_managerdb_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM infrastructure_coverage WHERE city = %s AND district = %s",
        (city, district)
    )
    result = cur.fetchall()
    cur.close()
    conn.close()
    return result

from repositories.connections import get_isp_managerdb_connection

def update_user_package(user_id: int, new_package_id: int) -> bool:
    """
    Kullanıcının paketini değiştirir.
    """
    conn = get_isp_managerdb_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            UPDATE user_package_usage
            SET package_id = %s, last_updated = NOW()
            WHERE user_id = %s
        """, (new_package_id, user_id))
        
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        print("Paket değiştirme hatası:", e)
        return False
    finally:
        cur.close()
        conn.close()


def get_internet_packages():
    """
    Mevcut internet paketlerini döndürür.
    """
    conn = get_isp_managerdb_connection()
    cur = conn.cursor()
    cur.execute("SELECT package_id, name, down_speed, up_speed, price FROM internet_packages")
    packages = cur.fetchall()
    cur.close()
    conn.close()
    return packages

def get_infrastructure_coverage_by_userid(user_id):
    conn = get_isp_managerdb_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT c.city, c.district, c.connection_type, c.available, c.last_updated
        FROM infrastructure_coverage c
        JOIN users u ON u.address = c.district
        WHERE u.user_id = %s
    """, (user_id,))
    coverage = cur.fetchone()
    cur.close()
    conn.close()
    return coverage

def update_modem_firmware(user_id):
    conn = get_isp_managerdb_connection()
    cur = conn.cursor()
    try:
        cur.execute("UPDATE modems SET status = 'updating', last_checked = NOW() WHERE user_id = %s", (user_id,))
        conn.commit()
        return True
    except:
        conn.rollback()
        return False
    finally:
        cur.close()
        conn.close()


def set_modem_maintenance(user_id, flag: bool):
    conn = get_isp_managerdb_connection()
    cur = conn.cursor()
    try:
        cur.execute("UPDATE modems SET maintenance_flag = %s WHERE user_id = %s", (flag, user_id))
        conn.commit()
        return True
    except:
        conn.rollback()
        return False
    finally:
        cur.close()
        conn.close()


def restart_modem(user_id):
    conn = get_isp_managerdb_connection()
    cur = conn.cursor()
    try:
        cur.execute("UPDATE modems SET last_restarted = NOW(), status = 'restarting' WHERE user_id = %s", (user_id,))
        conn.commit()
        return True
    except:
        conn.rollback()
        return False
    finally:
        cur.close()
        conn.close()

def get_internet_package_by_user(user_id):
    """
    Kullanıcının modemine atanmış paketi user_package_usage tablosundan alır
    ve internet_packages tablosundaki detayları döner.
    """
    conn = get_isp_managerdb_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT ip.package_id, ip.name, ip.down_speed, ip.up_speed, ip.price
        FROM user_package_usage upu
        JOIN internet_packages ip ON upu.package_id = ip.package_id
        WHERE upu.user_id = %s
        ORDER BY upu.usage_id DESC
        LIMIT 1
    """, (user_id,))
    row = cur.fetchone()
    cur.close()
    conn.close()

    if row:
        return {
            "package_id": row[0],
            "name": row[1],
            "down_speed": row[2],
            "up_speed": row[3],
            "price": row[4]
        }
    return None
