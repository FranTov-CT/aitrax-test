// Calculadora que solo suma y resta números con punto decimal (ej. "3.14", "-0.5").

const DECIMAL_REGEX = /^[+-]?\d+\.\d+$/;

function parseDecimal(value) {
    const text = String(value).trim();
    if (!DECIMAL_REGEX.test(text)) {
        throw new Error(`"${value}" no es un número con punto decimal (ej. 2.5)`);
    }
    return { number: Number(text), decimals: text.split('.')[1].length };
}

function calculate(a, operator, b) {
    const x = parseDecimal(a);
    const y = parseDecimal(b);
    const decimals = Math.max(x.decimals, y.decimals);

    let result;
    switch (operator) {
        case '+': result = x.number + y.number; break;
        case '-': result = x.number - y.number; break;
        default: throw new Error(`Operador no soportado: ${operator}. Usa + o -`);
    }

    // Redondea para evitar errores de coma flotante (ej. 0.1 + 0.2)
    return Number(result.toFixed(decimals));
}

if (require.main === module) {
    const [a, operator, b] = process.argv.slice(2);
    if (a !== undefined) {
        try {
            console.log(`${a} ${operator} ${b} =`, calculate(a, operator, b));
        } catch (err) {
            console.error('Error:', err.message);
            process.exit(1);
        }
    } else {
        console.log('Uso: node calculator2.js <decimal> <+|-> <decimal>');
        console.log('0.1 + 0.2 =', calculate('0.1', '+', '0.2'));
        console.log('10.5 - 4.25 =', calculate('10.5', '-', '4.25'));
    }
}

module.exports = { calculate };
