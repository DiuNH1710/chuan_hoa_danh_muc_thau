formulation_dict = {
    # 1. Thuốc viên uống
    "Viên": [
        "viên nén", "viên bao phim", "viên nén bao phim",
        "viên bao đường", "viên nén bao đường", "viên nhiều lớp",
        "viên ngậm", "viên nhai", "viên nén nhai", "viên nén rã trong miệng"
    ],
    "Viên nang": [
        "viên nang cứng", "viên nang mềm", "viên nang chứa vi hạt",
        "pellet", "vi nang", "vi cầu", "tiểu phân nano"
    ],
    "Viên hoàn cứng": [
        "hoàn cứng", "hồ hoàn", "lạp hoàn", "thủy hoàn",
        "hoàn nước - mật", "hoàn cứng bao đường", "hoàn cứng bao phim"
    ],
    "Viên hoàn giọt": ["viên hoàn giọt"],
    "Viên hoàn mềm": ["hoàn mềm", "mật hoàn"],
    "Viên bao tan ở ruột": [
        "viên tan ở ruột", "viên nén tan ở ruột", "viên bao phim tan ở ruột",
        "viên nang tan ở ruột", "bao tan trong ruột", "kháng dịch vị",
        "viên nang chứa pellet tan ở ruột", "viên nang cứng kháng acid dạ dày"
    ],
    "Viên giải phóng có kiểm soát": [
        "viên phóng thích kéo dài", "viên giải phóng kéo dài", "giải phóng chậm",
        "giải phóng biến đổi", "giải phóng hoạt chất theo chương trình",
        "viên chứa hạt giải phóng có kiểm soát", "viên cứng dạng lidose"
    ],
    "Viên hòa tan nhanh": [
        "viên hòa tan nhanh", "viên nén hòa tan", "viên rã nhanh", 
        "viên đông khô", "viên phân tán", "viên phân tán trong miệng"
    ],
    "Viên sủi": ["viên sủi", "viên nén sủi", "viên nén sủi bọt"],
    "Viên đặt dưới lưỡi": [
        "viên đặt dưới lưỡi", "viên nén đặt dưới lưỡi", "viên nang đặt dưới lưỡi",
        "viên nén ngậm dưới lưỡi"
    ],

    # 2. Thuốc uống dạng cốm, bột, hạt, dung dịch, hỗn dịch, siro, nhũ dịch
    "Bột/cốm/hạt pha uống": ["cốm pha uống", "bột pha uống", "hạt pha uống", "pha dung dịch uống", "pha hỗn dịch uống"],
    "Dung dịch/hỗn dịch/nhũ dịch uống": ["dung dịch uống", "hỗn dịch uống", "nhũ dịch uống", "siro", "elixir", "cao thuốc uống", "cồn thuốc uống", "rượu thuốc uống", "gel uống", "thuốc nước"],
    "Bột/cốm/hạt pha uống hòa tan nhanh": ["cốm sủi bọt", "bột sủi bọt", "hạt sủi bọt"],
    "Bột/cốm/hạt pha uống kháng dịch vị": ["cốm kháng dịch vị", "bột kháng dịch vị", "hạt kháng dịch vị", "bao tan ở ruột"],
    "Bột/cốm/hạt pha uống giải phóng có kiểm soát": [
        "cốm bao giải phóng có kiểm soát", "bột bao giải phóng có kiểm soát", "hạt bao giải phóng có kiểm soát",
        "phóng thích kéo dài", "giải phóng kéo dài", "giải phóng chậm", "giải phóng tại đích",
        "giải phóng hoạt chất theo chương trình", "giải phóng biến đổi"
    ],

    # 3. Thuốc tác dụng tại miệng
    "Thuốc kết dính niêm mạc miệng": ["viên kết dính niêm mạc miệng", "màng kết dính niêm mạc miệng", "miếng dán kết dính niêm mạc miệng", "màng đặt dưới lưỡi", "màng đặt trong má"],
    "Thuốc tác dụng tại niêm mạc miệng": ["dung dịch bôi miệng", "hỗn dịch bôi miệng", "cốm/bột/bột nhão/gel bôi", "miếng dán niêm mạc miệng", "thuốc xịt miệng", "thuốc súc miệng"],

    # 4. Thuốc xịt, phun mù, hít
    "Dung dịch/hỗn dịch khí dung": ["dung dịch khí dung", "hỗn dịch khí dung", "nhũ dịch khí dung"],
    "Thuốc hít/phun mù định liều": ["thuốc phun mù định liều", "bột siêu mịn phân liều", "dung dịch để hít", "hỗn dịch khí dung để hít"],
    "Thuốc xịt họng": ["dung dịch xịt họng", "hỗn dịch xịt họng"],
    "Thuốc xịt mũi": ["dung dịch xịt mũi", "hỗn dịch xịt mũi"],
    "Thuốc xịt ngoài da": ["dung dịch xịt ngoài da", "hỗn dịch xịt ngoài da", "gel xịt ngoài da", "phun mù xịt ngoài da"],
#
    "Hỗn dịch dùng đường nội khí quản": [
        "hỗn dịch dùng đường nội khí quản",
        "hỗn dịch bơm ống nội khí quản",
        "bột pha hỗn dịch dùng đường nội khí quản",
        "bột pha hỗn dịch bơm ống nội khí quản"
    ],
    # 5. Thuốc nhỏ mắt, mũi, tai
    "Thuốc nhỏ mắt": [
        "dung dịch thuốc nhỏ mắt",
        "dung dịch thuốc nhỏ mắt, mũi",
        "dung dịch nhỏ mắt",
        "hỗn dịch nhỏ mắt",
        "nhũ tương nhỏ mắt",
        "gel nhỏ mắt",
        "bột vô khuẩn pha nhỏ mắt"
    ],
    "Thuốc tra mắt": ["thuốc mỡ tra mắt", "gel tra mắt", "cream tra mắt", "thuốc bôi mí mắt"],
    "Thuốc nhỏ mắt tác dụng kéo dài": ["dung dịch nhỏ mắt kéo dài", "hỗn dịch nhỏ mắt kéo dài", "nhũ tương nhỏ mắt kéo dài"],
    "Hệ cài đặt vào mắt": ["implant mắt", "thuốc tiêm nhãn cầu", "thuốc tiêm dịch kính", "thuốc tiêm tiền phòng", "thuốc tiêm dưới kết mạc", "thuốc tiêm nhu mô giác mạc"],
    "Thuốc nhỏ mũi": [
        "dung dịch thuốc nhỏ mũi",
        "dung dịch thuốc nhỏ mắt, mũi",
        "dung dịch nhỏ mũi",
        "hỗn dịch nhỏ mũi",
        "bột pha nhỏ mũi"
    ],
    "Thuốc rửa mũi": ["bột pha dung dịch rửa mũi", "dung dịch rửa mũi", "hỗn dịch rửa mũi"],
    "Thuốc nhỏ tai": [
        "dung dịch thuốc nhỏ tai",
        "dung dịch nhỏ tai",
        "hỗn dịch nhỏ tai",
        "bột pha nhỏ tai"
    ],

    # 6. Thuốc tiêm, tiêm truyền
    "Thuốc tiêm": [
        "dung dịch tiêm",
        "hỗn dịch tiêm",
        "nhũ dịch tiêm",
        "bột pha tiêm",
        "dung dịch đậm đặc pha tiêm",
        "dung dịch đậm đặc để pha tiêm",
        "dịch treo vô khuẩn",
        "dung môi pha tiêm"
    ],
    "Thuốc tiêm đông khô": ["thuốc tiêm đông khô", "bột đông khô pha tiêm", "bột đông khô pha tiêm truyền", "bột đông khô pha dung dịch"],
    "Thuốc tiêm liposome/nano/phức hợp lipid": ["thuốc tiêm dạng liposome", "thuốc tiêm nano", "thuốc tiêm phức hợp lipid"],
    "Thuốc tiêm nhãn cầu": ["thuốc tiêm nhãn cầu", "thuốc tiêm dịch kính", "thuốc tiêm tiền phòng", "thuốc tiêm dưới kết mạc", "thuốc tiêm nhu mô giác mạc"],
    "Thuốc tiêm tác dụng kéo dài": ["thuốc tiêm polyme", "thuốc tiêm gel", "thuốc tiêm vi cầu", "thuốc tiêm nano", "thuốc tiêm hỗn dịch", "thuốc tiêm nhũ tương"],
    "Thuốc tiêm đóng sẵn trong dụng cụ tiêm": ["bút tiêm phân liều", "bơm tiêm phân liều", "dung dịch pha sẵn", "hỗn dịch pha sẵn"],
    "Thuốc cấy dưới da": ["thuốc implant dưới da", "thuốc tiêm dưới da cấy phóng thích chậm", "thuốc cấy dưới da giải phóng kéo dài", "thuốc cấy dưới da dạng bơm tiêm"], 
    "Thuốc tiêm truyền": [
        "dung dịch đậm đặc để pha tiêm truyền",
        "dung dịch đậm đặc pha tiêm truyền",
        "dung dịch đậm đặc để pha dung dịch tiêm truyền",
        "bột pha tiêm truyền",
        "bột đông khô pha tiêm truyền",
        "hỗn dịch tiêm truyền",
        "dung dịch tiêm truyền",
        "nhũ dịch tiêm truyền"
    ],

    # 7. Thuốc đặt, thuốc thụt
    "Viên đặt âm đạo": ["viên nén đặt âm đạo", "viên nang đặt âm đạo", "viên đạn đặt âm đạo", "viên trứng đặt âm đạo"],
    "Thuốc thụt/bôi âm đạo": ["dung dịch thụt âm đạo", "hỗn dịch thụt âm đạo", "nhũ tương thụt âm đạo", "gel đặt/thụt âm đạo", "dung dịch/gel/kem bôi âm đạo"],
    "Vòng đặt âm đạo": ["vòng đặt âm đạo", "vòng gắn hệ điều trị âm đạo", "màng đặt âm đạo"],
    "Hệ phân phối thuốc đặt âm đạo": ["hệ phân phối thuốc đặt/thụt âm đạo"],
    "Hệ phân phối thuốc đặt giải phóng có kiểm soát": ["hệ phân phối thuốc đặt âm đạo có kiểm soát", "hệ phân phối thuốc đặt trực tràng", "hệ phóng thích thuốc qua dụng cụ đặt tử cung"],
    "Thuốc đặt niệu đạo": ["viên đặt niệu đạo", "bút chì đặt niệu đạo", "gel nhỏ niệu đạo"],
    "Thuốc đặt hậu môn/trực tràng": ["viên nén đặt hậu môn", "viên đạn", "gel đặt hậu môn/trực tràng"],
    "Thuốc thụt hậu môn/trực tràng": ["dung dịch thụt hậu môn", "hỗn dịch thụt hậu môn", "nhũ tương thụt hậu môn", "gel thụt hậu môn"],

    # 8. Thuốc khác
    "Thuốc dùng ngoài": [
        "thuốc mỡ bôi ngoài da",
        "kem bôi ngoài da",
        "gel bôi ngoài da",
        "bột nhão bôi ngoài da",
        "cồn thuốc dùng ngoài",
        "hỗn dịch bôi ngoài da",
        "dung dịch bôi ngoài da",
        "nhũ dịch bôi ngoài da",
        "dầu xoa ngoài da",
        "cao dán dùng ngoài",
        "bột bôi ngoài da",
        "dùng ngoài da"
    ],
    "Miếng dán": ["miếng dán", "cao dán"],
    "Keo bọt (nhũ dịch) phun/xịt trên da": ["keo bọt", "nhũ dịch phun/xịt trên da"],
    "Hệ điều trị qua da": ["hệ điều trị qua da"],
    "Dung dịch thẩm phân": ["dung dịch lọc máu", "dung dịch lọc thận", "dịch lọc máu", "dịch thẩm tách máu"],
    "Dung dịch thẩm phân phúc mạc": ["dung dịch thẩm phân phúc mạc"],
    "Thuốc gội đầu": ["gel gội đầu", "kem gội đầu", "dầu gội đầu", "dung dịch gội đầu", "hỗn dịch gội đầu"],
    "Dung dịch gây tê": ["dung dịch gây tê", "dung dịch tiêm gây tê"],
    "Thuốc gây mê đường hô hấp": ["dung dịch gây mê đường hô hấp", "chất lỏng gây mê đường hô hấp", "thuốc mê đường hô hấp"],
    "Dung dịch rửa vô khuẩn": ["dung dịch rửa vô khuẩn", "dung dịch tiêm/rửa nội soi bàng quang", "dung dịch vô khuẩn dùng phẫu thuật"]
}