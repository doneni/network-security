from scapy.layers.http import *

# print HTTPResponse packet
packets = sniff(lfilter = lambda f : f.haslayer(HTTPResponse), iface='eth0', prn = lambda x : x[HTTPResponse].show())

# print HTTPRequest packet 
packets = sniff(lfilter=lambda f : f.haslayer(HTTPRequest), iface='eth0', prn = lambda x : x.sprintf('{IP:%IP.src% -> %IP.dst%\n}{Raw: %Raw.load%\n}'))
