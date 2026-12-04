# judge.py — «قاضی» لاگ‌های سرور
# این فایل را یک برنامه‌نویس عجول نوشته و دقیقاً چهار باگ دارد.
# رفتار درست هر Function در docstring همان Function نوشته شده است؛ ملاک فقط همین docstring هاست.
# نام و ورودی و خروجی هیچ Function ای را عوض نکن.

def split_line(line):
    """یک خط لاگ را به فهرست پنج فیلد (بدون فاصله‌ی اضافه) تبدیل می‌کند.
    اگر خط دقیقاً پنج فیلد نداشته باشد یا هر کدام از فیلدها خالی باشد، None برمی‌گرداند."""
    parts = line.split('|')
    if len(parts) != 5:
        return None
    fields = []
    for p in parts:
        fields.append(p.strip())
    if fields[0] == '':
        return None
    return fields


def hour_of(time_text):
    """ساعت را از متنی مثل '07:14:22' یا '7:14:22' به عدد صحیح برمی‌گرداند (مثلاً 7)."""
    return int(time_text[:2])


def is_server_error(status):
    """status یک عدد صحیح است. اگر بین 500 و 599 باشد (خود 500 و 599 هم) True، وگرنه False."""
    return status >= 500 and status <= 599


def kind_of(status):
    """نوع پاسخ: 'server' برای 500 و بالاتر، 'client' برای 400 تا 499، و 'ok' برای بقیه."""
    if status >= 500:
        return 'server'
    elif status >= 400:
        return 'client'
    else:
        return 'ok'


def count_ips(ips, counts=None):
    """تعداد تکرار هر IP در فهرست ips را در یک dict برمی‌گرداند.
    اگر counts داده شود، به همان اضافه می‌کند؛ اگر داده نشود، از یک dict تازه و خالی شروع می‌کند."""
    if counts is None:
        counts = {}
    for ip in ips:
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def top(counts, k):
    """k جفت (کلید، تعداد) پرتکرار را از بیشتر به کمتر برمی‌گرداند؛ در تساوی، کلیدی که از نظر حروف کوچک‌تر است اول می‌آید."""
    items = list(counts.items())
    items.sort(key=lambda x: (-x[1], x[0]))
    return items[1:k + 1]


def percent(part, total):
    """درصد part از total با یک رقم اعشار (مثلاً 12.5). اگر total صفر باشد 0.0 برمی‌گرداند."""
    if total == 0:
        return 0.0
    return round(part * 100 / total, 1)


def count_valid(lines):
    """تعداد خط‌های سالم یک فهرست از خط‌ها. خط خالی شمرده نمی‌شود؛ خط سالم یعنی split_line برایش None نباشد."""
    n = 0
    for line in lines:
        if line.strip() == '':
            continue
        if split_line(line) is not None:
            n += 1
    return n


def busiest(hours):
    """hours یک dict از ساعت (عدد) به تعداد است. ساعتی را برمی‌گرداند که بیشترین تعداد را دارد؛
    در تساوی، ساعت کوچک‌تر. اگر dict خالی باشد None."""
    best = None
    for h in sorted(hours):
        if best is None or hours[h] >= hours[best]:
            best = h
    return best
