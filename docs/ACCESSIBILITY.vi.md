# Truy cập

Rozumari là hệ thống quản lý thuốc dành cho bệnh nhân và người chăm sóc. Khả năng truy cập là một yêu cầu chức năng: người dùng phải có thể hiểu lịch trình, ngăn đựng thuốc và thông báo về liều thuốc bị bỏ lỡ hoặc dùng sai ngăn.

## Phạm vi

Áp dụng các nguyên tắc sau cho:

- Bảng điều khiển web trong `apps/web`
- Ứng dụng di động trong `apps/mobile`
- Các thành phần dùng chung trong `packages/ui`
- Thông báo của firmware, màn hình LCD, còi báo và các ngăn vật lý
- Nội dung email và thông báo đẩy
- Tài liệu và phương tiện của dự án

## Yêu cầu về trải nghiệm người dùng

### Cấu trúc và điều hướng

- Sử dụng HTML ngữ nghĩa cho các vùng mốc, tiêu đề, danh sách, bảng, biểu mẫu và hộp thoại.
- Cung cấp tên truy cập mô tả cho mọi điều khiển tương tác.
- Duy trì thứ tự bàn phím và thứ tự đọc bằng trình đọc màn hình hợp lý.
- Không để các thao tác liên quan đến thuốc phụ thuộc vào hành động di chuột, kéo thả hoặc chuyển động chính xác.
- Đảm bảo mọi tính năng web có thể sử dụng bằng bàn phím. Giữ tiêu điểm luôn hiển thị và trả tiêu điểm về vị trí có thể dự đoán sau khi hộp thoại, menu hoặc hành động đóng lại.
- Tránh sử dụng giá trị `tabindex` dương.

### Biểu mẫu và thông tin thuốc

- Sử dụng nhãn hiển thị thay vì chỉ dùng văn bản giữ chỗ.
- Liên kết thông báo xác thực với trường tương ứng bằng mô tả truy cập hoặc vùng trực tiếp.
- Không truyền đạt trạng thái liều thuốc chỉ bằng màu sắc. Hãy thêm văn bản và, khi hữu ích, biểu tượng kèm văn bản thay thế.
- Chỉ rõ thuốc, ngăn đựng, lịch trình, ngày và giờ trong nhãn cùng phần tóm tắt xác nhận.
- Yêu cầu xác nhận rõ ràng đối với các thao tác mang tính phá hủy hoặc nhạy cảm, chẳng hạn như hủy liều hoặc thay đổi người chăm sóc.
- Giữ lại nội dung người dùng đã chỉnh sửa nếu xác thực thất bại.

### Trình bày trực quan

- Cung cấp độ tương phản đủ cho văn bản, điều khiển, biểu tượng và chỉ báo trạng thái.
- Hỗ trợ thay đổi kích thước văn bản và thu phóng trình duyệt mà không làm mất nội dung hoặc chức năng.
- Không sử dụng nội dung nhấp nháy hoặc hoạt ảnh chuyển động nhanh. Nếu cần chuyển động, hãy cung cấp phương án thay thế không chuyển động và tuân thủ tùy chọn giảm chuyển động.
- Sử dụng khoảng cách và vùng chạm đủ lớn cho người dùng có khả năng khéo léo hạn chế.
- Tránh bố cục khó sử dụng trên khung nhìn nhỏ hoặc khi kích thước văn bản hệ thống tăng lên.

### Cảnh báo bằng âm thanh và trên thiết bị

- Không bao giờ chỉ dựa vào âm thanh làm cơ chế nhắc nhở hoặc cảnh báo duy nhất.
- Cung cấp thông báo bằng hình ảnh hoặc rung cho mọi lời nhắc uống thuốc bằng âm thanh, nếu nền tảng hỗ trợ.
- Không để cảnh báo lặp lại đột ngột to lên hoặc khó dừng.
- Làm cho các mẫu còi dễ phân biệt và ghi chép ý nghĩa của chúng. Đồng thời hiển thị cùng thông tin trên màn hình LCD.
- Văn bản trên thiết bị phải ngắn gọn, tương phản cao và dễ đọc ở khoảng cách xem phù hợp.
- Khi có thể, cho phép người dùng hoặc người chăm sóc cấu hình kiểu cảnh báo và nhắc nhở.

### Thông báo

- Sử dụng tiêu đề và nội dung thông báo ngắn gọn, cụ thể.
- Nêu rõ bệnh nhân hoặc hồ sơ, ngăn đựng, thuốc và thao tác cần thực hiện khi phù hợp.
- Tránh cảnh báo ngụ ý rằng đã thực hiện một hành động trong khi thực tế chỉ là lời nhắc hoặc đồng bộ không thành công.
- Duy trì nội dung tương đương chỉ bằng văn bản cho nội dung thông báo trực quan.

## Danh sách kiểm tra phát triển

Trước khi hợp nhất thay đổi ảnh hưởng đến hành vi dành cho người dùng:

- [ ] Chạy các kiểm tra khả năng truy cập tự động cho thay đổi web.
- [ ] Kiểm tra điều hướng chỉ bằng bàn phím và trạng thái tiêu điểm hiển thị.
- [ ] Kiểm tra ở mức thu phóng 200% và kích thước văn bản di động phổ biến.
- [ ] Kiểm tra với trình đọc màn hình có sẵn trên các nền tảng được hỗ trợ.
- [ ] Xác minh nhãn, tên, vai trò, trạng thái và thông báo xác thực.
- [ ] Kiểm tra rằng mọi trạng thái đều có thể truy cập mà không phụ thuộc vào màu sắc.
- [ ] Xác minh hộp thoại, menu và cửa sổ bật lên quản lý và khôi phục tiêu điểm.
- [ ] Xác minh lời nhắc bằng âm thanh có nội dung tương đương bằng hình ảnh và, khi được hỗ trợ, bằng rung.
- [ ] Kiểm tra thông báo vẫn dễ hiểu khi đọc to hoặc xem trong lịch sử thông báo.
- [ ] Rà soát văn bản LCD của firmware, bộ đếm thời gian và mẫu còi trong môi trường ít thị lực và ồn ào.
- [ ] Kiểm tra với tùy chọn giảm chuyển động và không hoạt ảnh được bật.
- [ ] Xác nhận tài liệu và sơ đồ có các phương án thay thế bằng văn bản hữu ích.

## Hướng dẫn kiểm thử

### Web

Sử dụng công cụ hỗ trợ khả năng truy cập của trình duyệt và công nghệ hỗ trợ để kiểm tra thủ công. Công cụ tự động có thể phát hiện tên bị thiếu và lỗi cấu trúc, nhưng không thể thay thế kiểm thử bàn phím và trình đọc màn hình.

Ít nhất, hãy kiểm tra:

1. Đăng nhập và khôi phục tài khoản
2. Tạo và chỉnh sửa lịch trình thuốc
3. Cấu hình ngăn đựng
4. Cảnh báo bỏ lỡ liều và dùng sai ngăn
5. Cài đặt thông báo cho người chăm sóc
6. Lịch sử tuân thủ và bộ lọc
7. Hộp thoại xác nhận và lỗi

### Di động

Kiểm tra VoiceOver và TalkBack khi các API nền tảng liên quan có sẵn. Xác minh kích thước văn bản động, thứ tự tiêu điểm của trình đọc màn hình, nhãn nút, cách xử lý thông báo và điều khiển sử dụng bằng màn hình cảm ứng.

### Firmware và phần cứng

Thực hiện kiểm thử trực tiếp cho:

- Khả năng nhìn thấy LCD trong điều kiện thiếu sáng và ánh nắng trực tiếp
- Khả năng đọc màn hình của người dùng thị lực kém
- Độ to và phạm vi âm lượng của còi
- Tín hiệu ngăn đựng bằng xúc giác và hình ảnh
- Hoạt động không phụ thuộc vào một giác quan duy nhất
- Hành vi an toàn khi bỏ lỡ lời nhắc hoặc đồng bộ thất bại

## Nội dung và phương tiện

- Sử dụng văn bản liên kết có ý nghĩa; không dùng “bấm vào đây”.
- Cung cấp văn bản thay thế ngắn gọn cho hình ảnh mang thông tin và văn bản thay thế để trống cho hình ảnh trang trí.
- Thêm phụ đề và bản chép lời cho video hướng dẫn hoặc thông báo.
- Không chỉ dựa vào sơ đồ hoặc ảnh chụp màn hình để truyền tải hướng dẫn thiết lập hoặc an toàn của dự án.
- Khi báo cáo rào cản khả năng truy cập trong issue hoặc thảo luận, hãy nêu nền tảng, công nghệ hỗ trợ, phiên bản trình duyệt hoặc ứng dụng và các bước để tái hiện.

## Tiêu chuẩn

Khi phù hợp, dự án hướng đến việc đáp ứng WCAG 2.2 AA cho nội dung web và các hướng dẫn khả năng truy cập liên quan của nền tảng cho giao diện di động và thiết bị nhúng.

Yêu cầu khả năng truy cập có thể thay đổi đối với thiết bị y tế gần người dùng vật lý. Hành vi quan trọng đối với an toàn cần được người chăm sóc và người dùng dự kiến xem xét trước khi phát hành. Giao diện dễ tiếp cận không đồng nghĩa với hành vi an toàn khi thiếu kiểm tra, xác thực và kế hoạch khắc phục lỗi phù hợp.
