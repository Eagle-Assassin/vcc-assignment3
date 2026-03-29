import subprocess

NGINX_CONF = "/etc/nginx/conf.d/backend.conf"

LOCAL = "127.0.0.1:5000"
AZURE = "20.16.217.24:80"


def update_nginx(use_azure):
    config = "upstream backend {\n"
    if use_azure:
        config += f"    server {AZURE} ;\n"
        config += f"    server {LOCAL} backup;\n"
    else:
        config += f"    server {LOCAL};\n"

    config += "}\n"

    # Write config
    with open(NGINX_CONF, "w") as f:
        f.write(config)
    # Validate config before reload
    result = subprocess.run(["sudo", "nginx", "-t"], capture_output=True)

    if result.returncode != 0:
        print("❌ NGINX config error:")
        print(result.stderr.decode())
        return

    # Reload NGINX
    subprocess.run(["sudo", "systemctl", "reload", "nginx"])
    print("✅ NGINX reloaded successfully")
