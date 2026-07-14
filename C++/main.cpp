#include <iostream>
#include <windows.h> // 추가: 윈도우 환경 설정을 위한 헤더

using namespace std;

int main() {

  // 추가: 윈도우 터미널(콘솔)의 출력 인코딩을 UTF-8로 강제 설정
  SetConsoleOutputCP(CP_UTF8);
  // 빠른 입출력을 위한 설정
  ios_base::sync_with_stdio(false);
  cin.tie(NULL);

  cout << "C++ 알고리즘 연습 환경이 세팅되었습니다!\n";

  return 0;
}
