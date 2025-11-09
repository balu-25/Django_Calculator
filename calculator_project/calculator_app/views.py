from django.shortcuts import render

def calculator_view(request):
    result = ''
    if request.method == 'POST':
        num1 = request.POST.get('num1')
        num2 = request.POST.get('num2')
        operator = request.POST.get('operator')

        try:
            n1 = float(num1)
            n2 = float(num2)

            if operator == '+':
                result = n1 + n2
            elif operator == '-':
                result = n1 - n2
            elif operator == '*':
                result = n1 * n2
            elif operator == '/':
                result = n1 / n2
            elif operator == '**':
                result=n1**n2
            elif operator =='//':
                result=n1//n2
            else:
                result = 'Invalid operator'
        except Exception as e:
            result = f'Error: {str(e)}'

    return render(request, 'calculator.html', {'result': result})
