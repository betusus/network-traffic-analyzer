import sys

from nfstream import NFStreamer

pcap_path = sys.argv[1]

flows = NFStreamer(source=pcap_path, statistical_analysis=True).to_pandas()
print("Akış saysısı:", len(flows))
print(flows[["dst_port", "protocol", "bidirectional_packets", "bidirectional_bytes"]].head(10))

flows.to_csv("flows.csv", index=False)

print("\nEn sık görülen portlar:")
print(flows["dst_port"].value_counts().head(10))

print("\nEn çok farklı porta bağlanan kaynaklar:")
print(flows.groupby("src_ip")["dst_port"].nunique().sort_values(ascending=False).head(5))