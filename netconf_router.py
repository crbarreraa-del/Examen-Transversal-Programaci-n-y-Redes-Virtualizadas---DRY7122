import datetime
from ncclient import manager
print(f"Fecha y Hora: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=========================================")

config_xml = """
<config>
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <hostname>Examen-DRY7122</hostname>
    <interface>
      <Loopback>
        <name>11</name>
        <ip><address><primary><address>11.11.11.11</address><mask>255.255.255.255</mask></primary></address></ip>
      </Loopback>
    </interface>
  </native>
</config>
"""
try:
    with manager.connect(host='192.168.56.101', port=830, username='admin', password='admin', hostkey_verify=False) as m:
        m.edit_config(target='running', config=config_xml)
        print("[+] NETCONF: Hostname modificado y Loopback 11 configurada de forma exitosa.")
except Exception as e:
    print(f"Error de conexión: {e}")