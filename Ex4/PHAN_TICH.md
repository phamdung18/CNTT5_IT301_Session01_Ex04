Phân tích và thiết kế: ước lượng thời gian chạy báo cáo đêm
1. Input / Output
Hàm	Đầu vào                                             (kiểu dữ liệu)	         Trả về khi hợp lệ	                  Trả về trong các bẫy                      
normalize(complexity)		                            Chuỗi	                 Một dạng trong SUPPORTED             None nếu không hỗ trợ
estimate_steps(complexity, n)	                        Chuỗi, số nguyên         Số bước, ít nhất là 1                None nếu sai độ phức tạp hoặc `n <= 0
growth_ratio(complexity, n1, n2)                        Chuỗi, hai số nguyên     Tỉ lệ bước, làm tròn 1 chữ số        None nếu một ước lượng bị lỗi
fits_window(complexity, n, steps_per_second, seconds)	Chuỗi, ba số		     Thông báo kịp hoặc không kịp         Báo không hỗ trợ hoặc n không dương
2. Các bước chuẩn hóa
Cách viết	      Sau bước 1	Sau bước 2	   ...	  Kết quả
" o(log N) "      o(logN)	 	O(log n)              O(log n)
"O( n log n )"	  O(nlogn)		O(n log n)            O(n log n)
"O(n²)"			  O(n²)         O(n^2)                O(n^2)
3. Mã giả của estimate_steps; vì sao dùng halvings
Dùng lại halvings vì hàm này đếm số lần chia đôi bằng số nguyên, không cần dùng math.log và tránh sai số số thực
4. growth_ratio của O(n) và O(log n)
Với O(n), số bước bằng chính n, nên tỉ lệ luôn là n2 / n1. Với O(log n), số lần chia đôi tăng rất chậm khi n tăng, nên tỉ lệ thường gần 1
5. Độ phức tạp
Hàm	               Thời gian	   Lý do
halvings		   O(log n)        Mỗi vòng chia n cho 2
estimate_steps	   O(log n)        Trường hợp O(log n) và O(n log n) gọi halvings